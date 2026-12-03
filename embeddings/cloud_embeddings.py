
class CloudEmbeddingProvider:
    """Interface for an approved cloud embedding service."""

    def __init__(self, model_name):
        self.model_name = model_name

    def embed_documents(self, texts):
        """Generate embeddings for document chunks."""
        raise NotImplementedError(
            "Connect an approved cloud embedding API."
        )

    def embed_query(self, text):
        """Generate an embedding for a search query."""
        raise NotImplementedError(
            "Connect an approved cloud embedding API."
        )
