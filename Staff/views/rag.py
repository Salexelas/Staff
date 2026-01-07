import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class SimpleRAG:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = faiss.IndexFlatL2(384)
        self.docs = []

    def add(self, texts):
        emb = self.model.encode(texts).astype("float32")
        self.index.add(emb)
        self.docs.extend(texts)

    def search(self, query, k=3):
        q = self.model.encode([query]).astype("float32")
        _, idx = self.index.search(q, k)
        return [self.docs[i] for i in idx[0] if i < len(self.docs)]