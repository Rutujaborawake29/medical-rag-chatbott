from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are a helpful AI assistant.

Use only the given context to answer.

If the answer is unavailable in the context, reply:
"I don't know based on the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""
)