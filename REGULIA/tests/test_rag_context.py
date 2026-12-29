from app.rag.retriever import search_documents

question = (
    "Comment une dette publique élevée peut-elle "
    "réduire l'efficacité de la politique monétaire ?"
)

results = search_documents(question, k=4)

print("\n===== CONTEXTE RECUPERE PAR REGULIA =====")

for i, result in enumerate(results, start=1):
    print(f"\n--- EXTRAIT {i} ---")
    print(f"Document : {result['source']}")
    print(f"Page : {result['page']}")
    print(f"Segment : {result['chunk_index']}")
    print("\nContenu :")
    print(result["content"])
    print("-" * 70)