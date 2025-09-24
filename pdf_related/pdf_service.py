import os
from fastapi import UploadFile
from user_service import create_user_folder

def save_pdf_file(uploaded_file: UploadFile, filename: str, user_id: str = None) -> str:
    """
    Save uploaded PDF file to the data directory, optionally under user/{user_id}.
    """
    if user_id:
        target_dir = create_user_folder(user_id)
    else:
        target_dir = "data"
    os.makedirs(target_dir, exist_ok=True)
    file_path = os.path.join(target_dir, filename)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.file.read())
    return file_path
