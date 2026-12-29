from app.rag.retriever import (
    search_documents,
    get_document_count
)


print("===== ETAT DE LA BASE REGULIA =====")

print(
    "Nombre de chunks stockés :",
    get_document_count()
)

question = "How can government debt affect monetary policy?"

results = search_documents(question, k=3)

print("\n===== RECHERCHE DOCUMENTAIRE =====")

for i, result in enumerate(results, start=1):
    print(f"\n--- Résultat {i} ---")
    print("Document :", result["source"])
    print("Page :", result["page"])
    print("Chunk :", result["chunk_index"])
    print("Contenu :", result["content"][:400])