import os
from pathlib import Path
from uuid import uuid4


def ensure_directory(path: str):
    """
    Create directory if it does not exist.
    """
    os.makedirs(path, exist_ok=True)


def get_file_extension(filename: str) -> str:
    """
    Return file extension in lowercase.
    Example: report.PDF -> .pdf
    """
    return Path(filename).suffix.lower()


def generate_safe_filename(original_filename: str) -> str:
    """
    Generate a unique safe filename while keeping original name readable.
    Example: report.pdf -> 3f8a2c1d_report.pdf
    """
    unique_id = uuid4().hex[:8]
    return f"{unique_id}_{original_filename}"