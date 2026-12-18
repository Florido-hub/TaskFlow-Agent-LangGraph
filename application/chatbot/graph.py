from pathlib import Path

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.graph.state import CompiledStateGraph
from langgraph.prebuilt import ToolNode

from application.chatbot.edges import decidir_proximo_passo
from application.chatbot.nodes.agent_node import criar_agent_node
from application.chatbot.state import AgentState
from config.model import criar_modelo
from application.tools.agent_tools import TOOLS

BASE_DIR = Path(__file__).resolve().parent.parent.parent
SYSTEM_PROMPT = (BASE_DIR / "config" / "prompt.txt").read_text(encoding="utf-8")


model = criar_modelo("google")
model_with_tools = model.bind_tools(TOOLS)


def build_graph()-> CompiledStateGraph:
    builder = StateGraph(AgentState)

    # Cria os nodes
    builder.add_node("agent", criar_agent_node(model_with_tools, SYSTEM_PROMPT))
    builder.add_node("tools", ToolNode(TOOLS))

    # Cria as edges
    builder.add_edge(START, "agent")
    #Conditional Edge
    builder.add_conditional_edges("agent", decidir_proximo_passo, {"tools": "tools", "end": END})
    # O resultado de tool_node retorna para o agent_node
    builder.add_edge("tools", "agent")

    checkpointer = InMemorySaver()


    return builder.compile(checkpointer=checkpointer)