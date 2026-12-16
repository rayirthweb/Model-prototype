"""Classify legal text into EuroVoc labels with the saved mBERT cyclic-MTM model.

Library use:
    from predict import LabelClassifier
    clf = LabelClassifier("mbert_mtm_classifier")
    clf.predict("COUNCIL REGULATION (EC) No ... on the import of ...")             # first 256 tokens (as in the paper)
    clf.predict(long_text, chunked=True)                                           # read the whole document
    clf.explain(long_text, label_index=12)                                         # which sentences support a label

Command line:
    python predict.py --model_dir mbert_mtm_classifier --text "Your document text"
    python predict.py --model_dir mbert_mtm_classifier --file act.pdf --whole_doc --explain
    python predict.py --model_dir mbert_mtm_classifier --input_dir docs --output results.csv --whole_doc

How reading works: the trained model reads at most 256 tokens at once. By default only the first 256 tokens of a
text are used, exactly as in the paper's experiments. With chunked / --whole_doc the text is cut into overlapping
256-token sections, each section is classified, and the per-label probabilities are combined (max or mean). That is
an inference-time convenience; the paper's reported metrics were measured with the default reading only.
"""
import argparse
import csv
import json
import os
import re
import sys
from typing import List, Optional, Union

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

# Sentence-ish boundaries (used for explanations): end punctuation followed by whitespace, or line breaks.
_SPLIT = re.compile(r"(?<=[.;:!?])\s+|\n+")


class LabelClassifier:
    def __init__(self, model_dir: str, device: Optional[str] = None):
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.tokenizer = AutoTokenizer.from_pretrained(model_dir)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_dir).to(self.device).eval()
        with open(os.path.join(model_dir, "classifier_meta.json"), encoding="utf-8") as f:
            meta = json.load(f)
        self.meta = meta
        self.labels = meta["labels"]                 # [{index, eurovoc_id, name}, ...]
        self.threshold = float(meta["threshold"])    # 0.5, as in the paper's methods
        self.max_length = int(meta.get("max_length", 256))
        self.window = self.max_length - 2            # content tokens per section ([CLS] and [SEP] take two)

    # ------------------------------------------------------------------ core model calls
    @torch.no_grad()
    def probabilities(self, texts: List[str], batch_size: int = 16) -> torch.Tensor:
        """Sigmoid probabilities, shape [len(texts), num_labels]. Each text is truncated to max_length tokens."""
        out = []
        for i in range(0, len(texts), batch_size):
            enc = self.tokenizer(texts[i:i + batch_size], truncation=True, padding=True,
                                 max_length=self.max_length, return_tensors="pt").to(self.device)
            out.append(torch.sigmoid(self.model(**enc).logits).cpu())
        return torch.cat(out)

    def _offsets(self, text: str):
        if not getattr(self.tokenizer, "is_fast", False):
            raise RuntimeError("Whole-document reading needs a fast tokenizer (tokenizer.json in the model folder).")
        enc = self.tokenizer(text, add_special_tokens=False, return_offsets_mapping=True,
                             truncation=False, verbose=False)
        return enc["offset_mapping"]

    def count_tokens(self, text: str) -> int:
        return len(self.tokenizer(text, add_special_tokens=False, truncation=False, verbose=False)["input_ids"])

    # ------------------------------------------------------------------ long documents
    def split_chunks(self, text: str, overlap: int = 32, max_chunks: int = 64):
        """Cut text into overlapping sections of at most `window` tokens.

        Returns (sections, total_sections_needed). Only the first `max_chunks` sections are returned.
        """
        offsets = self._offsets(text)
        n = len(offsets)
        if n <= self.window:
            return [text], 1
        overlap = max(0, min(overlap, self.window // 2))   # overlap can never exceed half a section
        step = self.window - overlap
        total = 1 + -(-(n - self.window) // step)    # ceil
        chunks = []
        for s in range(0, n, step):
            e = min(s + self.window, n)
            chunks.append(text[offsets[s][0]:offsets[e - 1][1]])
            if e == n or len(chunks) >= max_chunks:
                break
        return chunks, total

    def analyze(self, text: str, chunked: bool = False, aggregate: str = "max", overlap: int = 32,
                max_chunks: int = 64, batch_size: int = 16) -> dict:
        """Run the model and combine sections. aggregate: 'max' or 'mean' across sections."""
        if aggregate not in ("max", "mean"):
            raise ValueError("aggregate must be 'max' or 'mean'")
        chunks, total = ([text], 1)
        if chunked:
            chunks, total = self.split_chunks(text, overlap, max_chunks)
        probs = self.probabilities(chunks, batch_size)
        if len(chunks) == 1:
            combined = probs[0]
        elif aggregate == "mean":
            combined = probs.mean(0)
        else:
            combined = probs.max(0).values
        return {"chunks": chunks, "chunk_probs": probs, "probs": combined,
                "sections_total": total, "sections_used": len(chunks)}

    # ------------------------------------------------------------------ labels
    def select_labels(self, probs: torch.Tensor, threshold: Optional[float] = None,
                      top_k: Optional[int] = None, fallback: bool = True):
        """Turn probabilities into labels. Returns (labels, used_fallback)."""
        thr = self.threshold if threshold is None else float(threshold)
        used_fallback = False
        if top_k:
            idx = probs.topk(min(top_k, len(probs))).indices.tolist()
        else:
            idx = (probs >= thr).nonzero(as_tuple=True)[0].tolist()
            if not idx and fallback:
                idx = [int(probs.argmax())]
                used_fallback = True
        idx.sort(key=lambda j: -float(probs[j]))
        labels = [{"index": j, "eurovoc_id": self.labels[j]["eurovoc_id"], "name": self.labels[j]["name"],
                   "probability": round(float(probs[j]), 4)} for j in idx]
        return labels, used_fallback

    def predict(self, text: Union[str, List[str]], threshold: Optional[float] = None,
                top_k: Optional[int] = None, batch_size: int = 16, fallback: bool = True,
                chunked: bool = False, aggregate: str = "max", overlap: int = 32, max_chunks: int = 64):
        """Labels for one text (list of dicts) or several texts (list of lists), sorted by probability.

        - Default: every label with probability >= 0.5 (the threshold used in the paper's methods).
          If none reaches it, the single most likely label is still returned (fallback=True) so users never
          get an empty answer; pass fallback=False for strict thresholded output. This only affects what is
          displayed: the paper's metrics are computed in the training notebook at a strict 0.5.
        - threshold overrides 0.5; top_k instead returns the k most likely labels.
        - chunked=True reads the whole document (see module docstring).
        """
        single = isinstance(text, str)
        texts = [text] if single else list(text)
        if chunked:
            all_probs = [self.analyze(t, True, aggregate, overlap, max_chunks, batch_size)["probs"] for t in texts]
        else:
            all_probs = list(self.probabilities(texts, batch_size))
        results = [self.select_labels(p, threshold, top_k, fallback)[0] for p in all_probs]
        return results[0] if single else results

    # ------------------------------------------------------------------ explanations
    def explain(self, text: str, label_index: int, chunked: bool = False, aggregate: str = "max",
                overlap: int = 32, max_chunks: int = 64, batch_size: int = 16) -> dict:
        """Which sentences support one label? (leave-one-sentence-out)

        For each sentence the model's probability for the label is recomputed with that sentence removed;
        delta = probability(with) - probability(without). Positive delta = the sentence pushed the model
        towards the label; negative = it pushed against it. This measures what the model relied on; it is
        not proof that a sentence is legally the reason for a label.

        Works on the part of the text the model actually reads: the section with the highest probability for
        this label (whole-document mode), or the first 256 tokens (default mode). Text beyond that is returned
        with delta None.
        Returns {"segments": [{"text", "delta"}], "base_probability": float, "section": int, "sections": int}
        """
        a = self.analyze(text, chunked, aggregate, overlap, max_chunks, batch_size)
        section = int(a["chunk_probs"][:, label_index].argmax())
        chunk = a["chunks"][section]

        # Part of the chunk the model really reads, and the unread remainder.
        offsets = self._offsets(chunk)
        if len(offsets) > self.window:
            cut = offsets[self.window - 1][1]
            read, rest = chunk[:cut], chunk[cut:]
        else:
            read, rest = chunk, ""

        # Segment boundaries: each segment keeps its own trailing separator, so removing it leaves clean text.
        bounds = [0] + [m.end() for m in _SPLIT.finditer(read) if m.end() < len(read)]
        segs = [read[b:e] for b, e in zip(bounds, bounds[1:] + [len(read)])]

        base = float(self.probabilities([read], batch_size)[0][label_index])
        variants = ["".join(segs[:i] + segs[i + 1:]) for i in range(len(segs))]
        without = self.probabilities(variants, batch_size)[:, label_index]

        segments = []
        for seg, p in zip(segs, without.tolist()):
            segments.append({"text": seg, "delta": 0.0 if not seg.strip() else round(base - p, 4)})
        if rest:
            segments.append({"text": rest, "delta": None})
        return {"segments": segments, "base_probability": round(base, 4),
                "section": section + 1, "sections": a["sections_used"]}

    # ------------------------------------------------------------------ batch
    def classify_files(self, paths: List[str], threshold: Optional[float] = None, top_k: Optional[int] = None,
                       fallback: bool = True, chunked: bool = False, aggregate: str = "max") -> List[dict]:
        """Classify .txt/.md/.pdf/.docx files. One result row per file; a bad file gets an 'error' instead."""
        from doc_reader import read_document
        rows = []
        for path in paths:
            row = {"file": os.path.basename(path), "sections": None, "n_labels": 0, "labels": "",
                   "eurovoc_ids": "", "low_confidence_fallback": False, "error": "", "labels_detail": []}
            try:
                a = self.analyze(read_document(path), chunked, aggregate)
                labels, fb = self.select_labels(a["probs"], threshold, top_k, fallback)
                row.update({
                    "sections": a["sections_used"], "n_labels": len(labels),
                    "labels": "; ".join(f"{l['name']} ({l['probability']:.2f})" for l in labels),
                    "eurovoc_ids": ";".join(str(l["eurovoc_id"]) for l in labels),
                    "low_confidence_fallback": fb, "labels_detail": labels,
                })
            except Exception as e:  # keep going: one unreadable file should not stop a batch
                row["error"] = str(e)
            rows.append(row)
        return rows


def write_results(rows: List[dict], path: str) -> None:
    """Write batch rows to .json (full detail) or .csv (one line per file)."""
    if path.lower().endswith(".json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=2)
        return
    cols = ["file", "sections", "n_labels", "labels", "eurovoc_ids", "low_confidence_fallback", "error"]
    with open(path, "w", encoding="utf-8-sig", newline="") as f:   # utf-8-sig so Excel shows accents correctly
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def _print_labels(clf: LabelClassifier, labels: List[dict], text: Optional[str], args) -> None:
    for l in labels:
        print(f"  {l['probability']:.3f}  {l['eurovoc_id']}  {l['name']}")
        if args.explain and text is not None:
            ex = clf.explain(text, l["index"], chunked=args.whole_doc, aggregate=args.aggregate)
            top = sorted((s for s in ex["segments"] if s["delta"] and s["delta"] > 0),
                         key=lambda s: -s["delta"])[:3]
            for s in top:
                snippet = " ".join(s["text"].split())
                print(f"           why [{s['delta']:+.2f}]: {snippet[:140]}{'...' if len(snippet) > 140 else ''}")


def main():
    # Windows consoles often default to a legacy encoding that cannot print accented / non-Latin letters.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model_dir", required=True, help="folder saved by the training notebook")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="text to classify")
    src.add_argument("--file", help="a .txt / .md / .pdf / .docx file to classify")
    src.add_argument("--input_dir", help="classify every supported file in this folder (needs --output)")
    ap.add_argument("--output", help="results file for --input_dir: .csv or .json")
    ap.add_argument("--whole_doc", action="store_true", help="read the whole document in 256-token sections")
    ap.add_argument("--aggregate", choices=["max", "mean"], default="max", help="how to combine sections")
    ap.add_argument("--threshold", type=float, default=None, help="override the default threshold (0.5)")
    ap.add_argument("--top_k", type=int, default=None, help="return the k most likely labels instead")
    ap.add_argument("--no_fallback", action="store_true",
                    help="strict output: may return zero labels if none reaches the threshold")
    ap.add_argument("--explain", action="store_true", help="show the sentences that support each label")
    args = ap.parse_args()

    clf = LabelClassifier(args.model_dir)
    fallback = not args.no_fallback

    if args.input_dir:
        if not args.output:
            ap.error("--input_dir needs --output (e.g. results.csv)")
        from doc_reader import SUPPORTED
        paths = sorted(os.path.join(args.input_dir, n) for n in os.listdir(args.input_dir)
                       if n.lower().endswith(SUPPORTED))
        if not paths:
            ap.error(f"no supported files ({', '.join(SUPPORTED)}) in {args.input_dir}")
        rows = clf.classify_files(paths, args.threshold, args.top_k, fallback, args.whole_doc, args.aggregate)
        write_results(rows, args.output)
        for r in rows:
            print(f"{r['file']}: " + (r["labels"] or f"ERROR - {r['error']}"))
        print(f"\nSaved {len(rows)} result(s) to {args.output}")
        return

    text = args.text
    if args.file:
        from doc_reader import read_document
        text = read_document(args.file)

    if args.whole_doc:
        a = clf.analyze(text, True, args.aggregate)
        labels, fb = clf.select_labels(a["probs"], args.threshold, args.top_k, fallback)
        note = f", read {a['sections_used']} of {a['sections_total']} section(s)"
    else:
        labels = clf.predict(text, threshold=args.threshold, top_k=args.top_k, fallback=fallback)
        fb = bool(labels) and labels[0]["probability"] < (args.threshold or clf.threshold) and not args.top_k
        n_tok = clf.count_tokens(text)
        note = f", only the first {clf.max_length} of {n_tok} tokens read (use --whole_doc for all)" \
            if n_tok > clf.window else ""
    thr = args.threshold if args.threshold is not None else clf.threshold
    print(f"{len(labels)} label(s)" + ("" if args.top_k else f" at threshold {thr:.2f}") + note + ":")
    if fb:
        print("  (no label reached the threshold; showing the single most likely label - low confidence)")
    _print_labels(clf, labels, text, args)


if __name__ == "__main__":
    main()

