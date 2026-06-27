from app.services.vectorstore_service import get_or_create_collection


def retrieve_relevant_chunks(question: str, top_k: int = 4):
    """
    Retrieve the most relevant chunks from ChromaDB.
    """

    collection = get_or_create_collection()

    results = collection.query(
        query_texts=[question],
        n_results=top_k
    )

    retrieved = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    for doc, metadata in zip(documents, metadatas):
        retrieved.append({
            "page": metadata["page"],
            "source": metadata["source"],
            "text": doc
        })

    return retrieved