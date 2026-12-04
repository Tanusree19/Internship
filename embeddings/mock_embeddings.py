
import hashlib
import re
import numpy as np


class MockEmbeddingProvider:
    """Generate deterministic test vectors without a cloud API."""

    def __init__(self, dimension=384):
        self.dimension = dimension

    def _embed(self, text):
        vector = np.zeros(self.dimension, dtype=np.float32)

        # Convert text into tokens
        tokens = re.findall(r"\b\w+\b", text.lower())

        for token in tokens:
            # Generate a stable vector position
            digest = hashlib.sha256(
                token.encode("utf-8")
            ).digest()

            position = int.from_bytes(
                digest[:4], "big"
            ) % self.dimension

            vector[position] += 1.0

        # Normalize the vector
        norm = np.linalg.norm(vector)

        if norm > 0:
            vector = vector / norm

        return vector.tolist()

    def embed_documents(self, texts):
        """Generate test vectors for document chunks."""
        return [self._embed(text) for text in texts]

    def embed_query(self, text):
        """Generate a test vector for a search query."""
        return self._embed(text)
