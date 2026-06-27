import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path: str):
    """
    Extract text from a PDF page by page.

    Returns:
        List[dict] -> [
            {"page": 1, "text": "..."},
            {"page": 2, "text": "..."}
        ]
    """
    extracted_pages = []

    try:
        doc = fitz.open(pdf_path)

        for page_number, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()

            extracted_pages.append({
                "page": page_number,
                "text": text
            })

        doc.close()
        return extracted_pages

    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")