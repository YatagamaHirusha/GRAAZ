from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition

from state import GraazState
from tools import repo_tools
from nodes import tool_node, graaz_node, validator_node

# ---- Initialize the Graph ----
workflow = StateGraph(GraazState)
# we tell the graph to use our custom memory structure

# ---- Add nodes ----
# we can give them string names like "auditor" and "tools"
workflow.add_node("auditor", graaz_node)
workflow.add_node("tools", tool_node)
workflow.add_node("validator", validator_node)

# ---- Draw the Edges (control flow) ----

# always start by waking up the brain
workflow.add_edge(START, "auditor")

# Custom routing after the auditor thinks
def route_after_auditor(state):
    latest_message = state["messages"][-1]

    # if the auditor asked for a tool, go to the tools
    if hasattr(latest_message, 'tool_calls') and latest_message.tool_calls:
        return "tools"
    # if the auditor didn't ask for a tool, it must have written the draft report!
    # send it to validator, instead of ending.
    else:
        return "validator"

# --- before adding validator ----
# After  the brain thinks, where do we go?
# the 'tools_condition' automatically checks the brain's output
# if it asked for tool -> it routes to 'tools'
# if it gave a final answer -> it routes to END
# workflow.add_conditional_edges("auditor", tools_condition)

# After the hands (tools) finish working, where do we go?
# always go back to the brain, so it can read the tool's output!
# workflow.add_edge("tools", "auditor")
# ----------------------------------

# apply our custom routing rule
workflow.add_conditional_edges("auditor", route_after_auditor)

# tools always go back to auditor
workflow.add_edge("tools", "auditor")

# after the validator is done, the job is finished
workflow.add_edge("validator", END)

# ---- Compile the Agent ----
# this locks the graph in and makes it ready to run
security_agent = workflow.compile()