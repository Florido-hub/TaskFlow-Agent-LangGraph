from langchain_core.messages import SystemMessage
from langchain_core.runnables import RunnableConfig

from application.chatbot.state import AgentState


def criar_agent_node(modelo, system_prompt: str):
    """
    Cria o nó responsável por interpretar a mensagem
    e decidir se deve utilizar alguma ferramenta.
    """

    def agent_node(state: AgentState):
        mensagens = [
            SystemMessage(content=system_prompt),
            *state["messages"],
        ]

        resposta = modelo.invoke(mensagens)

        return {
            "messages": [resposta]
        }

    return agent_node