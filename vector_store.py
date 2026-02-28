import faiss
import numpy as np

class VectorStore:
    def __init__(self, embeddings):
        # Normalize embeddings for cosine similarity
        embeddings = np.array(embeddings)
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1, norms)  # Avoid division by zero
        normalized_embeddings = embeddings / norms
        
        # Use Inner Product (cosine similarity) instead of L2 distance
        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(np.array(normalized_embeddings))

    def search(self, query_embedding, top_k=15):
        # Normalize query embedding
        query_embedding = np.array([query_embedding])
        query_norm = np.linalg.norm(query_embedding)
        if query_norm > 0:
            query_embedding = query_embedding / query_norm
        
        # Search (higher score = more similar)
        similarities, indices = self.index.search(
            query_embedding, top_k
        )
        return indices[0]