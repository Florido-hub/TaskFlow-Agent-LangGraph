from typing import Literal

from langchain_core.messages import AIMessage

from application.chatbot.state import AgentState


def decidir_proximo_passo(state: AgentState) -> Literal["tools", "end"]:
    """
    Verifica se o modelo solicitou a execução de alguma ferramenta.
    """

    ultima_mensagem = state["messages"][-1]

    if isinstance(ultima_mensagem, AIMessage):
        if ultima_mensagem.tool_calls:
            return "tools"

    return "end"