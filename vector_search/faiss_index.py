
import faiss
import numpy as np


class FAISSVectorStore:

    def __init__(self, dimension=384):
        self.dimension = dimension

        # Create a Flat L2 vector index
        self.index = faiss.IndexFlatL2(dimension)

        # Store corresponding document chunks
        self.chunks = []

    def add_vectors(self, vectors, chunks):
        vectors = np.asarray(vectors, dtype=np.float32)

        if vectors.ndim != 2 or vectors.shape[1] != self.dimension:
            raise ValueError("Invalid vector dimensions")

        if len(vectors) != len(chunks):
            raise ValueError("Vectors and chunks count must match")

        self.index.add(vectors)
        self.chunks.extend(chunks)

        print("Vectors added:", len(vectors))

    def search(self, query_vector, top_k=3):
        query_vector = np.asarray(
            query_vector, dtype=np.float32
        ).reshape(1, -1)

        if query_vector.shape[1] != self.dimension:
            raise ValueError("Invalid query vector dimension")

        if not 1 <= top_k <= self.index.ntotal:
            raise ValueError("Invalid top_k value")

        distances, indices = self.index.search(query_vector, top_k)

        results = []

        for distance, idx in zip(distances[0], indices[0]):
            results.append({
                "chunk": self.chunks[idx],
                "distance": float(distance)
            })

        return results


if __name__ == "__main__":

    store = FAISSVectorStore(dimension=3)

    # Temporary sample vectors for testing FAISS
    vectors = [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.9, 0.1, 0.0]
    ]

    chunks = [
        "Introduction to MAF Agent Builder",
        "Database and storage operations",
        "Agent workflow and document processing"
    ]

    store.add_vectors(vectors, chunks)

    query = [[0.95, 0.05, 0.0]]

    results = store.search(query, top_k=2)

    print("\nSearch Results:")

    for result in results:
        print(result)
