from app.services.pdf_reader import extract_pdf_text
from app.rag.chunker import split_document
from app.rag.vector_store import create_vector_store


# 1. Extraction du document
document = extract_pdf_text(
    "data/incoming/document_test.pdf"
)

# 2. Découpage en chunks
chunks = split_document(document)

print("Nombre de chunks :", len(chunks))

# 3. Création de la base vectorielle
vector_store = create_vector_store(chunks)

print("Indexation terminée !")

# 4. Recherche sémantique
question = "How can government debt affect monetary policy?"

results = vector_store.similarity_search(
    question,
    k=3
)

print("\n===== RÉSULTATS DE RECHERCHE =====")

for i, result in enumerate(results, start=1):
    print(f"\n--- Résultat {i} ---")
    print("Source :", result.metadata["source"])
    print("Page :", result.metadata["page"])
    print("Contenu :", result.page_content[:500])