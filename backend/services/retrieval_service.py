import faiss
import numpy as np
import os
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

INDEX_PATH = "backend/db/faiss_index/index.bin"
TEXTS_PATH = "backend/db/faiss_index/texts.npy"

def get_embedding(text: str):
    return np.array(model.encode(text), dtype="float32")

def load_faiss():
    if not os.path.exists(INDEX_PATH):
        return None, []

    index = faiss.read_index(INDEX_PATH)
    texts = np.load(TEXTS_PATH, allow_pickle=True)
    return index, texts

def retrieve_context(query: str, k=3):
    index, texts = load_faiss()

    if index is None:
        return ""

    query_vector = get_embedding(query).reshape(1, -1)
    distances, indices = index.search(query_vector, k)

    results = [texts[i] for i in indices[0] if i < len(texts)]
    return "\n".join(results)