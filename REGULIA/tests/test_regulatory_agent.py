
from app.agents.regulatory_agent import analyze_regulation

task = (
    "Identifie les dispositions, recommandations "
    "et mécanismes institutionnels concernant "
    "la dette publique et la politique monétaire."
)

result = analyze_regulation(task)

print("\n===== AGENT REGLEMENTAIRE =====")
print("Agent :", result["agent"])
print("Statut :", result["status"])

print("\n===== ANALYSE REGLEMENTAIRE =====")
print(result["answer"])

print("\n===== SOURCES =====")
for source in result["sources"]:
    print(f"{source['document']} | Page {source['page']}")
