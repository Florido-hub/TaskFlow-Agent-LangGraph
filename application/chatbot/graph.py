from pathlib import Path

from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import InMemorySaver

from application.chatbot.state import AgentState
from application.chatbot.nodes.agent_node import criar_agent_node
from application.chatbot.edges import decidir_proximo_passo
from config.model import criar_modelo

from application.tools.agent_tools import (
    consultar_tarefas,
    criar_tarefa,
    atualizar_tarefa,
    iniciar_tarefa,
    concluir_tarefa,
)

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SYSTEM_PROMPT = (
    BASE_DIR / "config" / "prompt.txt"
).read_text(encoding="utf-8")

FERRAMENTAS = [
    consultar_tarefas,
    criar_tarefa,
    atualizar_tarefa,
    iniciar_tarefa,
    concluir_tarefa,
]



model = criar_modelo()
model_with_tools = model.bind_tools([
    consultar_tarefas,criar_tarefa,atualizar_tarefa,iniciar_tarefa,concluir_tarefa])


builder = StateGraph(AgentState)

# Cria os nodes
builder.add_node("agent", criar_agent_node(model_with_tools, SYSTEM_PROMPT))
builder.add_node("tools", ToolNode(FERRAMENTAS))

# Cria as edges
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", decidir_proximo_passo,{"tools": "tools","end": END})
builder.add_edge("tools", "agent")


checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)

# Gera um png do grafo
graph.get_graph().draw_mermaid_png(output_file_path="graph.png")