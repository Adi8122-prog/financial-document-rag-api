from fastapi import APIRouter
from .document_schema import DocumentMetadata

router = APIRouter()

documents_metadata = []

@router.post("/documents/metadata")
def add_metadata(data: DocumentMetadata):

    documents_metadata.append(data)

    return {
        "message": "Metadata added successfully",
        "data": data
    }

@router.get("/documents/metadata")
def get_metadata():

    return documents_metadata