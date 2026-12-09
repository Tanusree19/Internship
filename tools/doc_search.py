from tools.tool_logger import log_tool_execution


def doc_search(query: str) -> str:
    """Search project documentation using a keyword query."""

    log_tool_execution("doc_search", query)

    documents = {
        "mongodb": "MongoDB stores application data and session information.",
        "neo4j": "Neo4j stores relationships between workflows, steps and data sources.",
        "faiss": "FAISS supports vector indexing and similarity search.",
        "object storage": "Sealos S3-compatible storage stores uploaded documents."
    }

    query = query.lower()

    for keyword, content in documents.items():
        if keyword in query:
            return content

    return "No matching project information found."