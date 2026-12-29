
from app.agents.invoice_agent import analyze_invoice

task = "Analyse les informations relatives aux factures presentes dans les documents."

result = analyze_invoice(task)

print("\n===== AGENT FACTURES =====")
print("Agent :", result["agent"])
print("Statut :", result["status"])

print("\n===== ANALYSE =====")
print(result["answer"])

print("\n===== SOURCES =====")
for source in result["sources"]:
    print(f"{source['document']} | Page {source['page']}")
