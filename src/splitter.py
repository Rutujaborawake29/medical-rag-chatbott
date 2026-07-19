from langchain_text_splitters import RecursiveCharacterTextSplitter
from setting.config import CHUNK_SIZE,CHUNK_OVERLAP

def split_documents(all_docs):
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
        )
    split_doc=splitter.split_documents(all_docs)
    return split_doc
