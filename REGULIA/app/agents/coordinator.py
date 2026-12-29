
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from app.agents.invoice_agent import analyze_invoice
from app.agents.justification_agent import analyze_justification
from app.agents.regulatory_agent import analyze_regulation


# ==========================================
# 1. ETAT PARTAGE DU WORKFLOW
# ==========================================

class ReguliaState(TypedDict):
    task: str

    invoice_result: dict
    justification_result: dict
    regulatory_result: dict

    final_report: str


# ==========================================
# 2. NOEUD : AGENT FACTURES
# ==========================================

def invoice_node(state: ReguliaState):

    print("\n[REGULIA] Execution de l'Agent Factures...")

    result = analyze_invoice(state["task"])

    return {
        "invoice_result": result
    }


# ==========================================
# 3. NOEUD : AGENT JUSTIFICATIFS
# ==========================================

def justification_node(state: ReguliaState):

    print("\n[REGULIA] Execution de l'Agent Justificatifs...")

    result = analyze_justification(state["task"])

    return {
        "justification_result": result
    }


# ==========================================
# 4. NOEUD : AGENT REGLEMENTAIRE
# ==========================================

def regulatory_node(state: ReguliaState):

    print("\n[REGULIA] Execution de l'Agent Reglementaire...")

    result = analyze_regulation(state["task"])

    return {
        "regulatory_result": result
    }


# ==========================================
# 5. NOEUD : FUSION DES RESULTATS
# ==========================================

def fusion_node(state: ReguliaState):

    print("\n[REGULIA] Fusion des resultats...")

    invoice = state["invoice_result"]["answer"]
    justification = state["justification_result"]["answer"]
    regulatory = state["regulatory_result"]["answer"]

    report = f"""
========================================
       RAPPORT GLOBAL REGULIA
========================================

1. ANALYSE DES FACTURES

{invoice}


2. ANALYSE DES JUSTIFICATIFS

{justification}


3. ANALYSE REGLEMENTAIRE

{regulatory}

========================================
       FIN DU RAPPORT
========================================
"""

    return {
        "final_report": report
    }


# ==========================================
# 6. CONSTRUCTION DU GRAPHE
# ==========================================

def build_regulia_graph():

    graph = StateGraph(ReguliaState)

    # Enregistrement des noeuds
    graph.add_node("invoice", invoice_node)
    graph.add_node("justification", justification_node)
    graph.add_node("regulatory", regulatory_node)
    graph.add_node("fusion", fusion_node)

    # Déclenchement parallèle des trois agents
    graph.add_edge(START, "invoice")
    graph.add_edge(START, "justification")
    graph.add_edge(START, "regulatory")

    # Barrière de synchronisation :
    # la fusion attend les trois agents
    graph.add_edge(
        ["invoice", "justification", "regulatory"],
        "fusion"
    )

    # Fin du workflow
    graph.add_edge("fusion", END)

    return graph.compile()


# ==========================================
# 7. EXECUTION DU WORKFLOW
# ==========================================

def run_regulia(task: str):

    app = build_regulia_graph()

    initial_state: ReguliaState = {
        "task": task,
        "invoice_result": {},
        "justification_result": {},
        "regulatory_result": {},
        "final_report": ""
    }

    return app.invoke(initial_state)
