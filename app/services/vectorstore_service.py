import chromadb
from chromadb.utils import embedding_functions
from app.core.config import settings

# Create embedding function using sentence-transformers
embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Create persistent Chroma client
chroma_client = chromadb.PersistentClient(path=settings.CHROMA_DB_DIR)


def get_or_create_collection(collection_name: str = "document_chunks"):
    """
    Get existing Chroma collection or create a new one.
    """
    collection = chroma_client.get_or_create_collection(
        name=collection_name,
        embedding_function=embedding_fn
    )
    return collection


def store_chunks_in_chroma(chunks, collection_name: str = "document_chunks"):
    """
    Store chunked documents in ChromaDB.

    Each chunk should have:
    {
        "chunk_id": "...",
        "text": "...",
        "page": 1,
        "source": "file.pdf"
    }
    """
    collection = get_or_create_collection(collection_name)

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:
        ids.append(chunk["chunk_id"])
        documents.append(chunk["text"])
        metadatas.append({
            "page": chunk["page"],
            "source": chunk["source"]
        })

    if ids:
        collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )

    return {
        "collection_name": collection_name,
        "stored_chunks": len(ids)
    }