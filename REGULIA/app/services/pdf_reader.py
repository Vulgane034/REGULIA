
from pathlib import Path
from pypdf import PdfReader


def extract_pdf_text(file_path: str) -> dict:

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Document introuvable : {path}"
        )

    reader = PdfReader(str(path))

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        pages.append({
            "page": page_number,
            "content": text.strip()
        })

    full_text = "\n\n".join(
        f"PAGE {p['page']}\n{p['content']}"
        for p in pages
    )

    return {
        "filename": path.name,
        "total_pages": len(pages),
        "pages": pages,
        "full_text": full_text
    }
