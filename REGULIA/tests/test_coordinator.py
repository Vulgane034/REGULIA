
from app.agents.coordinator import run_regulia


task = (
    "Analyse le document fourni sous trois angles : "
    "informations relatives aux factures, "
    "pièces justificatives et exigences réglementaires."
)

print("\n====================================")
print("       DEMARRAGE DE REGULIA")
print("====================================")

result = run_regulia(task)

print("\n\n====================================")
print("       RAPPORT FINAL")
print("====================================")

print(result["final_report"])

print("\n===== STATUT DES AGENTS =====")

for key in [
    "invoice_result",
    "justification_result",
    "regulatory_result"
]:
    print(key, ":", result[key]["status"])
