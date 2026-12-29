from app.rag.rag_engine import generate_answer


question = (
    "Comment une dette publique élevée peut-elle "
    "réduire l'efficacité de la politique monétaire ?"
)

print("\n===== QUESTION =====")
print(question)

print("\n===== REPONSE DE REGULIA =====")

result = generate_answer(question)

print(result["answer"])

print("\n===== SOURCES DOCUMENTAIRES =====")

for source in result["sources"]:
    print(
        f"Document : {source['document']} "
        f"| Page : {source['page']}"
    )