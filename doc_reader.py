"""Read plain text out of .txt / .md / .pdf / .docx files.

PDF support covers PDFs that contain real text. Scanned PDFs (images of pages) have no text to extract and
would need OCR, which is not included.
"""
import os
import re

SUPPORTED = (".txt", ".md", ".pdf", ".docx")


def _clean(text: str) -> str:
    text = text.replace("\x00", "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _read_txt(path: str) -> str:
    with open(path, "rb") as f:
        raw = f.read()
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace")


def _read_pdf(path: str) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as e:
        raise ImportError("Reading PDFs needs the 'pypdf' package: pip install pypdf") from e
    reader = PdfReader(path)
    if reader.is_encrypted:
        try:
            reader.decrypt("")
        except Exception:
            raise ValueError("This PDF is password-protected.")
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def _read_docx(path: str) -> str:
    try:
        import docx
    except ImportError as e:
        raise ImportError("Reading Word files needs the 'python-docx' package: pip install python-docx") from e
    document = docx.Document(path)
    parts = [p.text for p in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            parts.append(" | ".join(cell.text.strip() for cell in row.cells))
    return "\n".join(parts)


def read_document(path: str) -> str:
    """Return the text of a document, or raise ValueError with a readable message."""
    ext = os.path.splitext(path)[1].lower()
    if ext in (".txt", ".md"):
        text = _read_txt(path)
    elif ext == ".pdf":
        text = _read_pdf(path)
    elif ext == ".docx":
        text = _read_docx(path)
    else:
        raise ValueError(f"Unsupported file type '{ext}'. Supported: {', '.join(SUPPORTED)}")
    text = _clean(text)
    if not text:
        hint = " It may be a scanned PDF (images only); OCR is not supported." if ext == ".pdf" else ""
        raise ValueError("No text could be extracted from this file." + hint)
    return text
