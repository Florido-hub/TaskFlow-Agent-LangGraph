from langchain_core.messages import HumanMessage

from application.chatbot.graph import graph


def perguntar(pergunta: str, sessao: str) -> str:
    config = {
        "configurable": {
            "thread_id": sessao
        }
    }

    resposta = graph.invoke(
        {
            "message": [
                HumanMessage(content=pergunta)
            ]
        },
        config=config
    )

    return resposta