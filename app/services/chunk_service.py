from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.constants import DEFAULT_CHUNK_SIZE, DEFAULT_CHUNK_OVERLAP


def chunk_extracted_pages(extracted_pages, source_filename: str):
    """
    Convert page-wise extracted text into chunked documents.

    Input:
        extracted_pages = [
            {"page": 1, "text": "..."},
            {"page": 2, "text": "..."}
        ]

    Output:
        [
            {
                "chunk_id": "page_1_chunk_1",
                "text": "...",
                "page": 1,
                "source": "sample.pdf"
            }
        ]
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=DEFAULT_CHUNK_SIZE,
        chunk_overlap=DEFAULT_CHUNK_OVERLAP
    )

    all_chunks = []

    for page_data in extracted_pages:
        page_number = page_data["page"]
        page_text = page_data["text"]

        # Skip empty pages
        if not page_text.strip():
            continue

        split_chunks = text_splitter.split_text(page_text)

        for idx, chunk_text in enumerate(split_chunks, start=1):
            all_chunks.append({
                "chunk_id": f"page_{page_number}_chunk_{idx}",
                "text": chunk_text,
                "page": page_number,
                "source": source_filename
            })

    return all_chunks