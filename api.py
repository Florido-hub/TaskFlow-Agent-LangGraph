from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.types import Command
from pydantic import BaseModel

from application.chatbot.graph import build_graph

state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # constrói o grafo uma única vez (o checkpointer precisa ser o mesmo entre requisições)
    state["graph"] = build_graph()
    yield


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # em produção, restrinja à origem do seu front
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatIn(BaseModel):
    message: str
    thread_id: str


class ResumeIn(BaseModel):
    confirmado: bool
    thread_id: str


class ChatOut(BaseModel):
    type: Literal["message", "interrupt"]
    content: str


def _formatar(resposta: dict) -> ChatOut:
    if resposta.get("__interrupt__"):
        interrupcao = resposta["__interrupt__"][0].value
        return ChatOut(type="interrupt", content=interrupcao["mensagem"])
    return ChatOut(type="message", content=resposta["messages"][-1].text)


@app.post("/chat", response_model=ChatOut)
def chat(body: ChatIn):
    config = RunnableConfig(configurable={"thread_id": body.thread_id})
    resposta = state["graph"].invoke(
        {"messages": [HumanMessage(content=body.message)]},
        config=config,
    )
    return _formatar(resposta)


@app.post("/resume", response_model=ChatOut)
def resume(body: ResumeIn):
    config = RunnableConfig(configurable={"thread_id": body.thread_id})
    resposta = state["graph"].invoke(Command(resume=body.confirmado), config=config)
    return _formatar(resposta)