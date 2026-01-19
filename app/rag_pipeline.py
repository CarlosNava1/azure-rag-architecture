"""
RAG pipeline.

Combines retrieval and generation stages.
"""

from app.retrieve import retrieve_context

def generate_answer(query: str) -> str:
    context = retrieve_context(query)

    # In production: call Azure OpenAI / LLM here
    answer = f"Answer generated using context: {context}"
    return answer

if __name__ == "__main__":
    question = "What is Retrieval-Augmented Generation?"
    response = generate_answer(question)

    print("Question:", question)
    print("Answer:", response)
