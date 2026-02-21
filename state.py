from typing import TypedDict, Annotated, List
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

# Memory definition of agent (class)
class GraazState(TypedDict):
    # this keep track of the conversation and the agent's internal monologue
    # 'add_message' ensures new thoughts are appended, not overwritten.
    messages: Annotated[List[BaseMessage], add_messages]

    # here we store the path to the cloned repository
    repo_path: str

    # agent will store the files it thinks are suspicious here
    files_to_check: List[str]

    # agent will compile its final vulnerability report here
    final_report: str

    # this report is tempory
    draft_report: str
