"""
Retrieval module.

Represents semantic search over Azure AI Search.
"""

def retrieve_context(query: str) -> str:
    """
    Retrieves relevant context for a query.

    In production, this would query Azure AI Search.
    """
    print(f"[MOCK] Retrieving context for query: '{query}'")
    return "Relevant document context retrieved from Azure AI Search."
