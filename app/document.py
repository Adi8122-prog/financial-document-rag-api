from fastapi import APIRouter, UploadFile, File
import pdfplumber
from .embedding import create_embedding 
from .vector_store import add_document

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    text = ""

    with pdfplumber.open(file.file) as pdf:
        for page in pdf.pages:
            text += page.extract_text()

    embedding = create_embedding(text[:1000])

    add_document(text, embedding)

    return {
        "filename": file.filename,
        "text_preview": text[:500],
        "embedding_length": len(embedding)
    }