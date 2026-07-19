from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from setting.config import EMBEDDING_MODEL

embedding=HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

def vectordb(split_doc):
    vectors=FAISS.from_documents(split_doc,embedding)
    return vectors

    

