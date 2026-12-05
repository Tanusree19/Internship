
from sentence_transformers import SentenceTransformer


class SentenceTransformerEmbeddingProvider:
    """Generate real text embeddings using Sentence Transformers."""

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    ):
        print("Loading embedding model...")
        self.model = SentenceTransformer(model_name)
        print("Embedding model loaded successfully!")

    def embed_documents(self, texts):
        """Generate embeddings for document chunks."""
        if not texts:
            return []

        vectors = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return vectors.tolist()

    def embed_query(self, text):
        """Generate an embedding for a search query."""
        vector = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return vector.tolist()
