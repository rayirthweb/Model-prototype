"""Streamlit front end for the EuroVoc classifier; model is fetched from Hugging Face."""
import os
import tempfile

import streamlit as st
from huggingface_hub import snapshot_download

from doc_reader import SUPPORTED, read_document
from predict import LabelClassifier


st.set_page_config(page_title="EuroVoc Legal Text Classifier", page_icon="⚖️", layout="wide")
st.markdown("""
<style>
.stApp {background:#0a0a0a;color:#eee}
[data-testid="stHeader"] {background:#0a0a0a}
div.stButton > button[kind="primary"] {background:#f97316;color:#111;border:0}
</style>
<div style="text-align:center;padding:1.6rem 0 1rem;border-bottom:1px solid #f97316">
<h1 style="font-family:Georgia,serif;font-style:italic;font-weight:400">EuroVoc Legal Text Classifier</h1>
<p>Assign EuroVoc subject labels to EU legislation written in any of 23 languages.</p></div>
""", unsafe_allow_html=True)

MODEL_REPO = os.environ.get("MODEL_REPO_ID", "RayirthRickoid27/eurovoc-mbert-classifier")


@st.cache_resource(show_spinner="Loading the classifier (first load may take a few minutes)…")
def load_classifier():
    local_dir = snapshot_download(repo_id=MODEL_REPO, repo_type="model")
    return LabelClassifier(local_dir, device="cpu")


with st.sidebar:
    st.caption("Built on mBERT trained with cyclic multilingual training on MultiEURLEX.")
    st.caption("Long documents are processed in overlapping sections. The free hosting service may take a moment to wake up.")
    whole = st.checkbox("Read the whole document", value=False,
                        help="When off, the model reads the first 256 tokens. When on, it processes sections and combines results.")
    aggregate = st.selectbox("Combine sections", ["max", "mean"], help="Max keeps a label if any section scores high; mean averages scores across sections.")
    use_default = st.checkbox("Use the paper's default threshold", value=True)
    threshold = st.slider("Label threshold", 0.05, 0.95, 0.5, 0.05, disabled=use_default)

try:
    clf = load_classifier()
except Exception as exc:
    st.error("The model could not be loaded. Please try again later or contact the app owner.")
    st.caption(f"Setup detail: {exc}")
    st.stop()

tab_text, tab_batch, tab_about = st.tabs(["Classify", "Batch files", "About"])
with tab_text:
    text_in = st.text_area("Paste legal text", height=220, placeholder="Paste a passage from EU legislation…")
    upload = st.file_uploader("Or upload a PDF, Word, or text file", type=[x.lstrip(".") for x in SUPPORTED], key="single")
    if st.button("Classify text", type="primary"):
        try:
            if upload:
                suffix = os.path.splitext(upload.name)[1]
                with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
                    tmp.write(upload.getvalue())
                    temp_path = tmp.name
                try:
                    content = read_document(temp_path)
                finally:
                    os.unlink(temp_path)
            elif text_in.strip():
                content = text_in.strip()
            else:
                st.warning("Paste some text or upload a document first.")
                content = None
            if content:
                with st.spinner("Classifying…"):
                    result = clf.analyze(content, chunked=whole, aggregate=aggregate)
                    labels, fallback = clf.select_labels(result["probs"], None if use_default else threshold, None, True)
                st.subheader("Predicted EuroVoc labels")
                if fallback:
                    st.info("No label reached the threshold, so the single best guess is shown.")
                for item in labels:
                    st.write(f"**{item['name']}** · EuroVoc {item['eurovoc_id']} · {item['probability']:.1%}")
                    st.progress(min(1.0, max(0.0, item["probability"])))
                if whole:
                    st.caption(f"Read {result['sections_used']} of {result['sections_total']} document sections.")
                with st.expander("Why did it choose a label?"):
                    chosen = st.selectbox("Choose a label", labels, format_func=lambda x: x["name"], key="explain_label")
                    if st.button("Show sentence evidence"):
                        with st.spinner("Checking sentence evidence…"):
                            evidence = clf.explain(content, chosen["index"], chunked=whole, aggregate=aggregate)
                        for seg in evidence["segments"]:
                            if seg["delta"] is None:
                                st.markdown(f"> {seg['text']} *(not read by the model)*")
                            else:
                                st.write(f"{seg['text']}  *(effect: {seg['delta']:+.3f})*")
        except Exception as exc:
            st.error(f"Could not classify this input: {exc}")

with tab_batch:
    files = st.file_uploader("Choose multiple PDF, Word, or text files", type=[x.lstrip(".") for x in SUPPORTED], accept_multiple_files=True, key="batch")
    if st.button("Classify files", type="primary", disabled=not files):
        rows = []
        with st.spinner("Classifying files…"):
            for item in files:
                suffix = os.path.splitext(item.name)[1]
                with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
                    tmp.write(item.getvalue())
                    temp_path = tmp.name
                try:
                    content = read_document(temp_path)
                    result = clf.analyze(content, chunked=whole, aggregate=aggregate)
                    labels, fallback = clf.select_labels(result["probs"], None if use_default else threshold, None, True)
                    rows.append({"File": item.name, "Labels": "; ".join(x["name"] for x in labels), "Low confidence": fallback})
                except Exception as exc:
                    rows.append({"File": item.name, "Labels": "", "Low confidence": str(exc)})
                finally:
                    os.unlink(temp_path)
        st.dataframe(rows, use_container_width=True, hide_index=True)
        st.download_button("Download results as CSV", data=__import__("pandas").DataFrame(rows).to_csv(index=False), file_name="eurovoc_results.csv", mime="text/csv")

with tab_about:
    st.write("This prototype assigns subject labels from EuroVoc to EU legal text in 23 languages. It supports plain text, PDF, and Word documents. Scanned PDFs need OCR, which is not included.")
    st.write("For long documents, the model processes sections and combines their scores. Predictions are model suggestions, not legal advice.")

