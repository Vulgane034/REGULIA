from langchain_chroma import Chroma
from threading import Lock

from app.config import (
    CHROMA_DB_DIR,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL
)

from app.rag.vector_store import COLLECTION_NAME, get_embeddings
# ==========================================
# CLIENT CHROMA PARTAGE
# ==========================================

_VECTOR_STORE = None
_VECTOR_STORE_LOCK = Lock()


def get_vector_store():

    global _VECTOR_STORE

    # Vérification avant verrouillage
    if _VECTOR_STORE is None:

        with _VECTOR_STORE_LOCK:

            # Deuxième vérification après verrouillage
            if _VECTOR_STORE is None:

                print("[RAG] Initialisation du client ChromaDB...")

                _VECTOR_STORE = Chroma(
                    collection_name=COLLECTION_NAME,
                    embedding_function=get_embeddings(),
                    persist_directory=str(CHROMA_DB_DIR)
                )

                print("[RAG] Client ChromaDB initialisé.")

    return _VECTOR_STORE

def search_documents(question: str, k: int = 4):
    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        question,
        k=k
    )

    return [
        {
            "content": document.page_content,
            "source": document.metadata.get("source"),
            "page": document.metadata.get("page"),
            "chunk_index": document.metadata.get("chunk_index")
        }
        for document in results
    ]


def get_document_count():
    vector_store = get_vector_store()
    return vector_store._collection.count()