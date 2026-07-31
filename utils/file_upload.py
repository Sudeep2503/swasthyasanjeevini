"""File upload helpers for profile photos and future document attachments."""

import os
from pathlib import Path

from werkzeug.utils import secure_filename


ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}
MAX_FILE_SIZE = 5 * 1024 * 1024


def is_allowed_file(filename: str) -> bool:
    """Return True when the uploaded file extension is supported."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def save_upload(file_storage, upload_folder: str, prefix: str = "profile") -> str:
    """Persist an uploaded file to disk and return its stored path."""
    if file_storage is None or file_storage.filename == "":
        raise ValueError("No file selected")

    if not is_allowed_file(file_storage.filename):
        raise ValueError("Unsupported file type")

    upload_path = Path(upload_folder)
    upload_path.mkdir(parents=True, exist_ok=True)

    file_storage.stream.seek(0, os.SEEK_END)
    file_size = file_storage.stream.tell()
    file_storage.stream.seek(0)
    if file_size > MAX_FILE_SIZE:
        raise ValueError("File size exceeds 5 MB")

    filename = secure_filename(file_storage.filename)
    stored_name = f"{prefix}_{Path(filename).stem}_{os.urandom(8).hex()}{Path(filename).suffix.lower()}"
    destination = upload_path / stored_name
    file_storage.save(destination)
    return str(destination)
