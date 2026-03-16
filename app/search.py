from fastapi import APIRouter
from pydantic import BaseModel
from .embedding import create_embedding
from .vector_store import search_document

router = APIRouter()

class QueryRequest(BaseModel):
    query: str


@router.post("/documents/search")
def search_docs(request: QueryRequest):

    query_embedding = create_embedding(request.query)

    result = search_document(query_embedding)

    return {
        "query": request.query,
        "result": result[:500]
    }