import hashlib

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

from app.config import (
    CHROMA_DB_DIR,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL
)


COLLECTION_NAME = "regulia_documents_v2"


def get_embeddings():
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )


def create_vector_store(chunks):
    documents = []
    ids = []

    for chunk in chunks:
        document = Document(
            page_content=chunk["content"],
            metadata=chunk["metadata"]
        )

        # Identifiant stable pour chaque segment
        identifier = (
            f"{chunk['metadata']['source']}_"
            f"{chunk['metadata']['page']}_"
            f"{chunk['metadata']['chunk_index']}_"
            f"{chunk['content']}"
        )

        chunk_id = hashlib.sha256(
            identifier.encode("utf-8")
        ).hexdigest()

        documents.append(document)
        ids.append(chunk_id)

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(CHROMA_DB_DIR)
    )

    # Supprimer les anciennes versions de ces segments
    vector_store.delete(ids=ids)

    # Réindexer sans créer de doublons
    vector_store.add_documents(
        documents=documents,
        ids=ids
    )

    return vector_store