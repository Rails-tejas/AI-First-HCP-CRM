from langgraph.graph import StateGraph, END

from app.graph.state import CRMState
from app.graph.router import detect_intent

from app.tools.log_tool import log_tool
from app.tools.edit_tool import edit_tool
from app.tools.search_tool import search_tool
from app.tools.summary_tool import summary_tool
from app.tools.next_action_tool import next_action_tool


# ---------------- Router ----------------

def route(state: CRMState):

    intent = state["intent"]

    if intent == "LOG":
        return "log"

    elif intent == "EDIT":
        return "edit"

    elif intent == "SEARCH":
        return "search"

    elif intent == "SUMMARY":
        return "summary"

    else:
        return "next_action"


# ---------------- Graph ----------------

builder = StateGraph(CRMState)

builder.add_node("router", detect_intent)

builder.add_node("log", log_tool)
builder.add_node("edit", edit_tool)
builder.add_node("search", search_tool)
builder.add_node("summary", summary_tool)
builder.add_node("next_action", next_action_tool)

builder.set_entry_point("router")

builder.add_conditional_edges(
    "router",
    route,
    {
        "log": "log",
        "edit": "edit",
        "search": "search",
        "summary": "summary",
        "next_action": "next_action",
    },
)

builder.add_edge("log", END)
builder.add_edge("edit", END)
builder.add_edge("search", END)
builder.add_edge("summary", END)
builder.add_edge("next_action", END)

graph = builder.compile()


# ---------------- Agent Runner ----------------

def run_agent(message: str, form_data: dict = None):

    if form_data is None:
        form_data = {}

    initial_state = {
        "user_message": message,
        "intent": "",
        "response": "",
        "form_data": form_data,
    }

    result = graph.invoke(initial_state)

    return result