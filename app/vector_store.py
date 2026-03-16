import faiss
import numpy as np

dimension = 384
index = faiss.IndexFlatL2(dimension)

documents = []

def add_document(text, embedding):
    vector = np.array([embedding]).astype("float32")
    index.add(vector)
    documents.append(text)

def search_document(query_embedding):
    vector = np.array([query_embedding]).astype("float32")
    distances, indices = index.search(vector, 1)

    idx = indices[0][0]

    if idx < len(documents):
        return documents[idx]

    return "No document found"