
import faiss
import numpy as np


class VectorStore:

    def __init__(self):
        self.index = None
        self.chunks = []

    def add_embeddings(self, embeddings, chunks):

        vectors = np.array(
            embeddings,
            dtype="float32"
        )

        faiss.normalize_L2(vectors)

        dimension = vectors.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(vectors)

        self.chunks = chunks

        print("Embeddings stored successfully.")

    def search(self, query_embedding, top_k=3):

        if self.index is None or self.index.ntotal == 0:
            return []

        query_vector = np.array(
            [query_embedding],
            dtype="float32"
        )

        faiss.normalize_L2(query_vector)

        scores, indices = self.index.search(
            query_vector,
            min(top_k, self.index.ntotal)
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            results.append({
                "text": self.chunks[index]["text"],
                "source": self.chunks[index]["source"],
                "page": self.chunks[index].get("page"),
                "score": float(score)
            })

        return results
