from agent_framework import Agent

from tools.calculator import calculator
from tools.doc_search import doc_search
from tools.doc_vector_search import create_doc_vector_search_tool
from agents.logging_middleware import LoggingMiddleware


def create_agent(client, vector_store, embedding_provider):

    doc_vector_search = create_doc_vector_search_tool(
        vector_store,
        embedding_provider
    )

    agent = Agent(
        client=client,
        name="MAFAssistant",
        instructions="""
        You are a technical assistant for the MAF-Agent-Builder project.

        Available tools:
        1. calculator: Add two numbers.
        2. doc_search: Search basic project documentation.
        3. doc_vector_search: Search indexed documents using semantic similarity.

        Use the appropriate tool when needed.
        Explain results clearly.
        """,
        tools=[
            calculator,
            doc_search,
            doc_vector_search
        ],
        middleware=[LoggingMiddleware()]
    )

    return agent