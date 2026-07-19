from src.retriever import retriver_chain
from src.loader import load_documents
from src.splitter import split_documents
from src.vectorstore import vectordb

data=load_documents()
split_data=split_documents(data)
e=vectordb(split_data)
red=retriver_chain(e)


from fastapi import FastAPI,Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from pydantic import BaseModel

app=FastAPI()

templates = Jinja2Templates(directory="templates")

class QueryModel(BaseModel):
    query:str

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="chat.html"
)

@app.post("/qna")
def answering(query_model: QueryModel):
    response = red.invoke(query_model.query)
    print(response)
    return {
        "answer": response["result"]
    }