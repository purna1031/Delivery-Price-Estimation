from state import GraphState

def should_continue(state: GraphState) -> str:
    """Determines whether to continue to the next step or escalate."""
    if state.get("error_message"):
        return "escalate"
    return "continue"