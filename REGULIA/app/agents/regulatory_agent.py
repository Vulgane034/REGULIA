
from app.rag.retriever import search_documents
from app.llm import invoke_llm


def analyze_regulation(task: str) -> dict:
    """
    Agent spécialisé dans l'analyse réglementaire.
    """

    # 1. Recherche documentaire
    results = search_documents(task, k=4)

    if not results:
        return {
            "agent": "regulatory_agent",
            "status": "no_information",
            "answer": "Aucune disposition pertinente trouvée.",
            "sources": []
        }

    # 2. Construction du contexte
    context = ""

    for index, result in enumerate(results, start=1):
        context += f"""
[EXTRAIT {index}]
Document : {result['source']}
Page : {result['page']}
Contenu :
{result['content']}
"""

    # 3. Mission réglementaire
    prompt = f"""
Tu es l'Agent Réglementaire de REGULIA.

Ta mission est d'analyser les exigences réglementaires
présentes dans les documents fournis.

Recherche notamment :

- Les obligations réglementaires.
- Les conditions d'application.
- Les seuils et limites mentionnés.
- Les références des textes et articles.
- Les responsabilités des acteurs concernés.
- Les éventuels écarts identifiables.

RÈGLES :
- Utilise uniquement les extraits fournis.
- N'invente aucune disposition réglementaire.
- Ne transforme pas une recommandation en obligation.
- Ne cite pas un article absent du contexte.
- Distingue les faits et les interprétations.
- Si une information est absente, indique-le.
- Ne conclus pas à une non-conformité sans preuve suffisante.

MISSION :
{task}

CONTEXTE DOCUMENTAIRE :
{context}

Réponds exclusivement en français.
Présente une analyse claire et structurée.
"""

    # 4. Génération via la passerelle LLM
    response = invoke_llm(prompt)

    # 5. Résultat
    return {
        "agent": "regulatory_agent",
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
