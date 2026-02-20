# from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import ToolNode

from state import GraazState
from tools import repo_tools

# Initialize the brain
# llm = ChatOpenAI(model="gpt-4o", temperature=0)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
# we use temperature=0 because security analysis requires strict logic, not creative guessing

# Bind the tools
# in here, we attach our python functions to the llm.
llm_with_tools = llm.bind_tools(repo_tools)

# Define the reasoning node (the agent)
def graaz_node(state: GraazState):
    """
    This node looks at the conversation history and decides what to do next.
    It will either return a text response or a tool call request.
    """

    # grab the current list of messages from the State memory
    messages = state["messages"]

    # feed them to the llm
    response = llm_with_tools.invoke(messages)

    # return the new message. LangGraph's State automatically append this
    return {"messages": [response]}

# Define action node
# we don't need to write execution logic manually because ToolNode we create here will automatically
# catch tool requests from the llm, runs our python functions and returns the output as a
# 'ToolMessage' back to the state.
tool_node = ToolNode(repo_tools)