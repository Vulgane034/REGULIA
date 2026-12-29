
from langchain_ollama import ChatOllama

from app.config import OLLAMA_MODEL, OLLAMA_BASE_URL
from app.rag.retriever import search_documents


def get_llm():
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0
    )


def generate_answer(question: str):
    # 1. Recherche documentaire
    results = search_documents(question, k=4)

    if not results:
        return {
            "answer": "Aucune information pertinente trouvée.",
            "sources": []
        }

    # 2. Construction du contexte avec références
    context_parts = []

    for i, result in enumerate(results, start=1):
        context_parts.append(
            f"""
[EXTRAIT {i}]
Document : {result['source']}
Page : {result['page']}
Contenu :
{result['content']}
"""
        )

    context = "\n".join(context_parts)

    # 3. Instructions pour Qwen
    prompt = f"""
Tu es REGULIA, un assistant d'analyse documentaire
bancaire et financière.

OBJECTIF :
Répondre précisément à la question en français,
uniquement à partir des extraits fournis.

REGLES :
- Utilise exclusivement les informations du contexte.
- Ne complète pas les informations par tes connaissances.
- Ne répète jamais la même idée.
- Ne confonds pas un fait et une interprétation.
- Chaque affirmation importante doit comporter
  sa référence [Document, page].
- N'invente jamais une référence documentaire.
- Si les extraits sont insuffisants, indique-le.
- Si un mécanisme n'est pas établi par les extraits,
  ne le présente pas comme un fait.

FORMAT OBLIGATOIRE :

1. REPONSE SYNTHETIQUE
Présente directement la réponse en quelques phrases.

2. MECANISMES DOCUMENTES
Présente uniquement les mécanismes distincts
effectivement établis par les extraits.
Associe chaque mécanisme à sa référence.

3. LIMITES DE L'ANALYSE
Indique uniquement les informations manquantes,
les incertitudes ou les points que les extraits
ne permettent pas de conclure.
Ne répète pas les mécanismes précédents.

IMPORTANT :
Chaque partie doit apporter une information nouvelle.
Si une partie ne peut pas être renseignée,
dis-le explicitement.

CONTEXTE DOCUMENTAIRE :
{context}

QUESTION :
{question}

Réponds exclusivement en français.
"""

    # 4. Génération
    llm = get_llm()
    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": [
            {
                "document": result["source"],
                "page": result["page"]
            }
            for result in results
        ]
    }
