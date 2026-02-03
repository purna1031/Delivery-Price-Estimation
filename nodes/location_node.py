from state import GraphState

def location_node(state: GraphState) -> GraphState:
    """Adjusts cost for urban vs. rural locations."""
    location_type = state['inputs'].get('location_type', 'urban').lower()
    total_price = state['total_price']

    if location_type == 'rural':
        total_price += 15.0 
        state['action_log'].append("Rural location surcharge applied.")

    return {"total_price": total_price, "action_log": state['action_log']}