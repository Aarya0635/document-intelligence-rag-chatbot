import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings
from app.core.constants import ALLOWED_EXTENSIONS
from app.schemas.upload import UploadResponse, PagePreview, ChunkPreview
from app.utils.helpers import ensure_directory, get_file_extension, generate_safe_filename
from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import chunk_extracted_pages
from app.services.vectorstore_service import store_chunks_in_chroma

router = APIRouter()


@router.post("/pdf", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    # 1. Validate file extension
    extension = get_file_extension(file.filename)

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # 2. Ensure directories exist
    ensure_directory(settings.UPLOAD_DIR)
    ensure_directory(settings.CHROMA_DB_DIR)

    # 3. Generate safe filename
    safe_filename = generate_safe_filename(file.filename)
    save_path = os.path.join(settings.UPLOAD_DIR, safe_filename)

    # 4. Save file
    try:
        with open(save_path, "wb") as f:
            content = await file.read()
            f.write(content)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to save file: {str(e)}"
        )

    # 5. Extract text from PDF
    try:
        extracted_pages = extract_text_from_pdf(save_path)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF text extraction failed: {str(e)}"
        )

    # 6. Chunk extracted pages
    try:
        chunks = chunk_extracted_pages(extracted_pages, safe_filename)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chunking failed: {str(e)}"
        )

    # 7. Store chunks in ChromaDB
    try:
        chroma_result = store_chunks_in_chroma(chunks)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Vector store indexing failed: {str(e)}"
        )

    # 8. Build page previews
    page_previews = []
    for page_data in extracted_pages:
        preview_text = page_data["text"][:1000]
        page_previews.append(
            PagePreview(page=page_data["page"], text=preview_text)
        )

    # 9. Build chunk previews
    chunk_previews = []
    for chunk in chunks:
        chunk_previews.append(
            ChunkPreview(
                chunk_id=chunk["chunk_id"],
                page=chunk["page"],
                source=chunk["source"],
                text=chunk["text"][:500]
            )
        )

    # 10. Return response
    return UploadResponse(
        message="PDF uploaded, processed, chunked, and indexed successfully",
        filename=safe_filename,
        file_path=save_path,
        total_pages=len(extracted_pages),
        extracted_pages=page_previews,
        total_chunks=len(chunks),
        chunks=chunk_previews,
        collection_name=chroma_result["collection_name"],
        stored_chunks=chroma_result["stored_chunks"]
    )