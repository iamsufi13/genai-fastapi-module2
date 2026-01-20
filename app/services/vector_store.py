import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model ONCE
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

DIMENSION = 384  # embedding size for this model
index = faiss.IndexFlatL2(DIMENSION)

documents = []  # stores original text


def add_document(text: str):
    embedding = embedding_model.encode([text])
    index.add(np.array(embedding).astype("float32"))
    documents.append(text)


def search_documents(query: str, top_k: int = 3):
    if index.ntotal == 0:
        return []

    query_embedding = embedding_model.encode([query])
    distances, indices = index.search(
        np.array(query_embedding).astype("float32"),
        top_k
    )

    return [documents[i] for i in indices[0] if i < len(documents)]
