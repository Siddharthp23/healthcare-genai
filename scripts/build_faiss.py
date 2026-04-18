import faiss
import numpy as np
import os
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

DATA_PATH = "data/guidelines/"
INDEX_PATH = "backend/db/faiss_index/index.bin"
TEXTS_PATH = "backend/db/faiss_index/texts.npy"

def get_embedding(text):
    return np.array(model.encode(text), dtype="float32")

def load_documents():
    docs = []
    for file in os.listdir(DATA_PATH):
        with open(os.path.join(DATA_PATH, file), "r", encoding="utf-8") as f:
            docs.append(f.read())
    return docs

def build_index():
    docs = load_documents()
    embeddings = [get_embedding(doc) for doc in docs]

    dim = len(embeddings[0])
    index = faiss.IndexFlatL2(dim)

    index.add(np.array(embeddings))

    os.makedirs("backend/db/faiss_index", exist_ok=True)
    faiss.write_index(index, INDEX_PATH)
    np.save(TEXTS_PATH, docs)

if __name__ == "__main__":
    build_index()