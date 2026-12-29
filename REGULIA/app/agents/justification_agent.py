
from app.rag.retriever import search_documents
from app.llm import invoke_llm


def analyze_justification(task: str) -> dict:
    """
    Agent spécialisé dans l'analyse des pièces justificatives.
    """

    # 1. Rechercher les informations dans le RAG
    results = search_documents(task, k=4)

    if not results:
        return {
            "agent": "justification_agent",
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

    # 3. Définir la mission de l'agent
    prompt = f"""
Tu es l'Agent Justificatifs de REGULIA.

Ta mission est d'analyser les pièces justificatives
associées aux opérations bancaires et financières.

À partir des extraits fournis, recherche :

- La nature du justificatif.
- Le nom de l'émetteur.
- Le nom du bénéficiaire.
- La date du document.
- Le montant et la devise.
- Les références de l'opération.
- Les éventuelles incohérences visibles.

RÈGLES :
- N'invente aucune information.
- Si une information est absente, indique "Non renseigné".
- Distingue les faits des observations.
- Mentionne le document et la page.
- Ne considère pas une information absente comme une anomalie.
- Si les extraits sont insuffisants, indique-le.

MISSION :
{task}

CONTEXTE DOCUMENTAIRE :
{context}

Réponds exclusivement en français.
Présente ton analyse de manière claire et structurée.
"""

    # 4. Appeler le modèle via la passerelle LLM
    response = invoke_llm(prompt)

    # 5. Retourner le résultat
    return {
        "agent": "justification_agent",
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
