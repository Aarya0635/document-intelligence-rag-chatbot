from pydantic import BaseModel
from typing import List


class PagePreview(BaseModel):
    page: int
    text: str


class UploadResponse(BaseModel):
    message: str
    filename: str
    file_path: str
    total_pages: int
    extracted_pages: List[PagePreview]