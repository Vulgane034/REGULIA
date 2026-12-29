
from app.rag.retriever import search_documents
from app.llm import invoke_llm


def analyze_invoice(task: str) -> dict:
    """
    Agent spécialisé dans l'analyse documentaire des factures.
    """

    # 1. Rechercher les informations utiles dans le RAG
    results = search_documents(task, k=4)

    if not results:
        return {
            "agent": "invoice_agent",
            "status": "no_information",
            "answer": "Aucune information pertinente trouvée.",
            "sources": []
        }

    # 2. Construire le contexte documentaire
    context = ""

    for index, result in enumerate(results, start=1):
        context += f"""
[EXTRAIT {index}]
Document : {result['source']}
Page : {result['page']}
Contenu :
{result['content']}
"""

    # 3. Définir la mission spécialisée
    prompt = f"""
Tu es l'Agent Factures de REGULIA.

Ta mission est d'analyser les documents liés aux factures.

À partir des extraits fournis :
- Identifie le fournisseur, si disponible.
- Identifie le numéro de facture, si disponible.
- Identifie la date de facture.
- Identifie les montants HT et TTC.
- Identifie la devise.
- Identifie les taxes mentionnées.
- Signale les incohérences visibles dans les extraits.

RÈGLES :
- N'invente aucune information.
- Si une information est absente, indique "Non renseigné".
- Distingue les faits des observations.
- Mentionne le document et la page pour chaque information.
- Si les extraits ne permettent pas d'analyser la facture,
  indique clairement cette limite.

MISSION :
{task}

CONTEXTE DOCUMENTAIRE :
{context}

Réponds en français avec une présentation claire.
"""

    # 4. Interroger le modèle via la passerelle LLM
    response = invoke_llm(prompt)

    # 5. Retourner le résultat de l'agent
    return {
        "agent": "invoice_agent",
        "status": "completed",
        "answer": response.content,
        "sources": [
            {
                "document": result["source"],
                "page": result["page"]
            }
            for result in results
        ]
    }
