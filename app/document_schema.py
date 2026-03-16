from pydantic import BaseModel
from datetime import date

class DocumentMetadata(BaseModel):
    title: str
    company_name: str
    document_date: date
    description: str