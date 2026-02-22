import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# In-memory storage
documents = []
index = None


def create_vector_store(text_chunks):
    global index, documents

    documents = text_chunks

    embeddings = embedding_model.encode(text_chunks)
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))


def search_similar(query, top_k=3):
    global index, documents

    query_embedding = embedding_model.encode([query])
    distances, indices = index.search(np.array(query_embedding), top_k)

    results = [documents[i] for i in indices[0]]
    return results