from llama_index.core import PromptTemplate

# Strict RAG prompt
RAG_PROMPT = PromptTemplate(
    """
Answer the question using ONLY the context below.
If the answer is not present, say:
"I'm sorry, I don't have that information. Please contact the hospital directly."

Context:
{context_str}

Question:
{query_str}
"""
)
