from pathlib import Path
import uuid

def ingest_requirements(file):
    """Accepts either a file path (str/Path) or a Streamlit UploadedFile"""
    if isinstance(file, (str, Path)):
        text = Path(file).read_text()
    else:
        # Streamlit UploadedFile → read bytes → decode
        text = file.read().decode("utf-8")

    reqs = []
    for i, para in enumerate(text.split("\n")):  # line-based split for .txt
        if para.strip():
            reqs.append({
                "req_id": f"REQ-{i+1}",
                "title": para.strip()[:50],
                "text": para.strip()
            })
    return reqs
