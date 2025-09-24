from fastapi import FastAPI, UploadFile, File, HTTPException
from pdf_related.pdf_service import save_pdf_file

app = FastAPI()

@app.post("/upload-pdf/")
def upload_pdf(user_id: str, file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
    file_path = save_pdf_file(file, file.filename, user_id)
    return {"message": "PDF uploaded successfully.", "file_path": file_path, "user_id": user_id}
