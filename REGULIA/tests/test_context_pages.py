from app.services.pdf_reader import extract_pdf_text

document = extract_pdf_text("data/incoming/document_test.pdf")

pages_to_inspect = [3, 9, 10, 11]

for page in document["pages"]:
    if page["page"] in pages_to_inspect:
        print(f"\n{'=' * 25} PAGE {page['page']} {'=' * 25}")
        print(page["content"])
