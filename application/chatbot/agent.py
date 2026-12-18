import uuid

from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.types import Command
from rich.console import Console
from rich.markdown import Markdown

from application.chatbot.graph import build_graph
from application.chatbot.utils.banner import exibir_banner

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

    if resposta.get("__interrupt__"):
        interrupcao = resposta["__interrupt__"][0].value

        print(f"\n{interrupcao['mensagem']}")

        confirmacao = input(
            "\nConfirmar exclusão? (s/n): "
        ).strip().lower()

        confirmado = confirmacao in ["s", "sim"]

        resposta = graph.invoke(
            Command(resume=confirmado),
            config=config
        )

    return resposta

def _modo_interativo() -> None:
    sessao = str(uuid.uuid4())
    graph = build_graph()

    graph.get_graph().draw_mermaid_png(output_file_path="graph_update1.png")

    exibir_banner()

    while True:
        pergunta = input("-> ")
        print(" ")

        if pergunta.lower() in ["sair", "q"]:
            break

        result = perguntar(graph, pergunta, sessao)

        console.print(
            Markdown(f"**Agente:** {result['messages'][-1].text}")
        )
        print(" ")


if __name__ == "__main__":
    _modo_interativo()
