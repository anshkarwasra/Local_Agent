from fastapi import FastAPI
from config import MODEL_REGISTRY
from langchain.tools import tool 
from langchain_ollama import ChatOllama
from pydantic import BaseModel
from dotenv import load_dotenv
from typing import List,Dict,Literal
from ModelTypes.main import ChatRequest,ChatResponse

# loading the Env Vars 
load_dotenv()




ChatRequest.model_rebuild()


# intializing LLM

llm = ChatOllama(
    model= MODEL_REGISTRY["chat"]["model"],
)





app = FastAPI()


@app.get('/')
def read_root():
    return {'Hello': 'World'}


@app.post('/Local/Invoke')
def ansQuery(query : ChatRequest):
    query  = query.model_dump()['messages']
    result = llm.invoke(query)

    return  {
        "status": 200,
        "Content": result.content
    }



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app",host="127.0.0.1",port=5000,reload=True)