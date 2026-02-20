from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition

from state import GraazState
from tools import repo_tools
from nodes import tool_node, graaz_node

# ---- Initialize the Graph ----
workflow = StateGraph(GraazState)
# we tell the graph to use our custom memory structure

# ---- Add nodes ----
# we can give them string names like "auditor" and "tools"
workflow.add_node("auditor", graaz_node)
workflow.add_node("tools", tool_node)

# ---- Draw the Edges (control flow) ----

# always start by waking up the brain
workflow.add_edge(START, "auditor")

# After  the brain thinks, where do we go?
# the 'tools_condition' automatically checks the brain's output
# if it asked for tool -> it routes to 'tools'
# if it gave a final answer -> it routes to END
workflow.add_conditional_edges("auditor", tools_condition)

# After the hands (tools) finish working, where do we go?
# always go back to the brain, so it can read the tool's output!
workflow.add_edge("tools", "auditor")

# ---- Compile the Agent ----
# this locks the graph in and makes it ready to run
security_agent = workflow.compile()