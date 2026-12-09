import uuid

from langchain_core.messages import HumanMessage, AIMessage
from rich.console import Console
from rich.markdown import Markdown

from application.chatbot.graph import build_graph

console = Console()


def perguntar(pergunta: str, sessao: str) -> AIMessage:

    config = {
        "configurable": {
            "thread_id": sessao
        }
    }

    resposta = build_graph().invoke(
        {
            "messages":
                HumanMessage(content=pergunta)
        },
        config=config
    )

    return resposta


if __name__ == "__main__":
    sessao = str(uuid.uuid4())

    while True:
        pergunta = input("Você: ")

        if pergunta.lower() in ["sair", "exit"]:
            break

        result = perguntar(pergunta, sessao)
        console.print(
            Markdown(f"**Agente:** {result['messages'][-1].content}")
        )
        print(" ")
