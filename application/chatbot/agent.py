import uuid

from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.runnables import RunnableConfig
from rich.console import Console
from rich.markdown import Markdown

from application.chatbot.graph import build_graph

console = Console()


def perguntar(graph, pergunta: str, sessao: str):

    config = RunnableConfig(configurable={"thread_id": sessao})

    resposta = graph.invoke(
        {
            "messages": [
                HumanMessage(content=pergunta)
            ]
        },
        config=config
    )

    return resposta

def _modo_interativo(case: str) -> None:
    sessao = str(uuid.uuid4())
    graph = build_graph()

    print(f"==================TaskFlow Agent==================")
    print("Digite sua pergunta (ou 'q' para encerrar).\n")

    while True:
        pergunta = input("Você: ")
        print(" ")

        if pergunta.lower() in ["sair", "q"]:
            break

        result = perguntar(graph, pergunta, sessao)

        console.print(
            Markdown(f"**Agente:** {result['messages'][-1].content}")
        )
        print(" ")


if __name__ == "__main__":
    _modo_interativo()
