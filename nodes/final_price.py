from state import GraphState
def final_price_node(state: GraphState) -> GraphState:
    """Finalizes the total price and logs it."""
    total_price = round(state['total_price'], 2)
    state['action_log'].append(f"Total price calculated: ${total_price:.2f}.")
    return {"total_price": total_price, "action_log": state['action_log']}