
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_document(document: dict) -> list:
    """
    Découpe le contenu du PDF en blocs de texte.
    Chaque bloc conserve sa source et son numéro de page.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for page in document["pages"]:

        page_text = page["content"]

        if not page_text.strip():
            continue

        page_chunks = splitter.split_text(page_text)

        for index, content in enumerate(page_chunks):

            chunks.append({
                "content": content,
                "metadata": {
                    "source": document["filename"],
                    "page": page["page"],
                    "chunk_index": index
                }
            })

    return chunks
