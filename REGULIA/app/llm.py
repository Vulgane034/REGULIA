
from threading import Semaphore, Lock

from langchain_ollama import ChatOllama

from app.config import (
    OLLAMA_BASE_URL,
    OLLAMA_MODEL
)


# Une seule génération LLM à la fois
LLM_SEMAPHORE = Semaphore(1)

# Protection de l'initialisation du modèle
_LLM_INSTANCE = None
_LLM_LOCK = Lock()


def get_llm():

    global _LLM_INSTANCE

    if _LLM_INSTANCE is None:

        with _LLM_LOCK:

            if _LLM_INSTANCE is None:

                print("[LLM] Initialisation de Qwen...")

                _LLM_INSTANCE = ChatOllama(
                    model=OLLAMA_MODEL,
                    base_url=OLLAMA_BASE_URL,
                    temperature=0
                )

                print("[LLM] Qwen initialisé.")

    return _LLM_INSTANCE


def invoke_llm(prompt):

    llm = get_llm()

    print("[LLM] En attente du sémaphore...")

    with LLM_SEMAPHORE:

        print("[LLM] Génération en cours...")

        response = llm.invoke(prompt)

        print("[LLM] Génération terminée.")

        return response
