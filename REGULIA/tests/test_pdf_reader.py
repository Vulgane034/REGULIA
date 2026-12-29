
from app.services.pdf_reader import extract_pdf_text
from app.rag.chunker import split_document

document = extract_pdf_text(
    "data/incoming/document_test.pdf"
)

chunks = split_document(document)

print("\n===== TEST REGULIA =====")
print("Document :", document["filename"])
print("Pages :", document["total_pages"])
print("Nombre de chunks :", len(chunks))

for i, chunk in enumerate(chunks[:5], start=1):
    print(f"\n--- CHUNK {i} ---")
    print("Source :", chunk["metadata"]["source"])
    print("Page :", chunk["metadata"]["page"])
    print("Contenu :", chunk["content"][:200])
