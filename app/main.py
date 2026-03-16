from fastapi import FastAPI
from .database import engine
from . import models
from .auth import router as auth_router
from .document import router as document_router
from .search import router as search_router
from .metadata import router as metadata_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
app.include_router(document_router)
app.include_router(search_router)
app.include_router(metadata_router)

@app.get("/")
def root():
    return {"message": "API is running successfully!"}