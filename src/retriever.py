from langchain_classic.chains import RetrievalQA
from langchain_google_genai import ChatGoogleGenerativeAI #type:ignore
from setting.config import MODEL,TEMPERATURE,TOP_K,SEARCH_TYPE
from promptservice.prompt import prompt

from dotenv import load_dotenv

load_dotenv()

llm=ChatGoogleGenerativeAI(
    model=MODEL,
    temperature=TEMPERATURE,
    max_output_tokens=1024
    )

def retriver_chain(vectors):
    retriever = vectors.as_retriever(
        search_type=SEARCH_TYPE,
        search_kwargs={"k":TOP_K}
        )

    chain = RetrievalQA.from_chain_type(
        retriever=retriever,
        llm=llm,
        chain_type="stuff",
        chain_type_kwargs={
            "prompt":prompt
            },
        return_source_documents=True
    )
    return chain
