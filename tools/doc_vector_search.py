from tools.tool_logger import log_tool_execution
def create_doc_vector_search_tool(vector_store, embedding_provider):

    def doc_vector_search(query: str) -> str:
        """Search indexed project documents using semantic similarity."""

        if not query.strip():
            return "Please provide a search query."

        total_vectors = vector_store.index.ntotal

        if total_vectors == 0:
            return "No documents are currently indexed."

        query_vector = embedding_provider.embed_query(query)

        results = vector_store.search(
            query_vector,
            top_k=min(3, total_vectors)
        )

        output = []

        for i, result in enumerate(results, start=1):
            output.append(
                f"Result {i}:\n"
                f"Content: {result['chunk']}\n"
                f"Metadata: {result['metadata']}\n"
                f"Distance: {result['distance']:.4f}"
            )

        return "\n\n".join(output)
        log_tool_execution("doc_vector_search", query)
    return doc_vector_search
