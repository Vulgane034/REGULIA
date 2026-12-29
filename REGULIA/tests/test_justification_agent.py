
from app.agents.justification_agent import analyze_justification

task = "Analyse les pièces justificatives présentes dans les documents."

result = analyze_justification(task)

print("\n===== AGENT JUSTIFICATIFS =====")
print("Agent :", result["agent"])
print("Statut :", result["status"])

print("\n===== ANALYSE =====")
print(result["answer"])

print("\n===== SOURCES =====")
for source in result["sources"]:
    print(f"{source['document']} | Page {source['page']}")
