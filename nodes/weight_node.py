from state import GraphState
def weight_volume_node(state: GraphState) -> GraphState:
    """Adds a surcharge if weight exceeds a threshold."""
    weight = state['inputs'].get('weight', 0)
    total_price = state['total_price']
    
    if weight > 10: # Surcharge for items over 10kg
        surcharge = (weight - 10) * 2.5
        total_price += surcharge
        state['action_log'].append(f"Weight surcharge of ${surcharge:.2f} applied for {weight}kg.")

    return {"total_price": total_price, "action_log": state['action_log']}