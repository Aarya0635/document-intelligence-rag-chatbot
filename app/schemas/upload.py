from pydantic import BaseModel
from typing import List


class PagePreview(BaseModel):
    page: int
    text: str


class ChunkPreview(BaseModel):
    chunk_id: str
    page: int
    source: str
    text: str


class UploadResponse(BaseModel):
    message: str
    filename: str
    file_path: str
    total_pages: int
    extracted_pages: List[PagePreview]
    total_chunks: int
    chunks: List[ChunkPreview]
    collection_name: str
    stored_chunks: int