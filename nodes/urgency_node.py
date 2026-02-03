from state import GraphState
def urgency_node(state: GraphState) -> GraphState:
    """Applies a multiplier based on delivery urgency."""
    urgency = state['inputs'].get('urgency', 'standard').lower()
    total_price = state['total_price']
    
    if urgency == 'express':
        total_price *= 1.5
    elif urgency == 'same-day':
        total_price *= 2.0

    state['action_log'].append(f"Urgency multiplier applied for '{urgency}'.")
    return {"total_price": total_price, "action_log": state['action_log']}