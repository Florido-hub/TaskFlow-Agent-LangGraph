from typing import Annotated, TypedDict, Sequence, Optional

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    tarefa_exclusao: Optional[dict]
    exclusao_confirmada: Optional[bool]