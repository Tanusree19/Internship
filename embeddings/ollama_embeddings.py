
class EmbeddingProvider:
    """Base interface for document embedding providers."""

    def embed_documents(self, texts):
        raise NotImplementedError(
            "Implement this method using an approved embedding service."
        )

    def embed_query(self, text):
        raise NotImplementedError(
            "Implement this method using an approved embedding service."
        )
