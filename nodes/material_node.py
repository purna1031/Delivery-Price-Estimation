from state import GraphState

def material_price_node(state: GraphState) -> GraphState:
    """Calculates base price based on material type."""
    material_type = state['inputs'].get('material_type', 'standard').lower()
    base_price = 50.0  # Base delivery fee

    if material_type == 'fragile':
        base_price += 25.0
    elif material_type == 'perishable':
        base_price += 30.0
    elif material_type == 'heavy':
        base_price += 40.0
    
    state['action_log'].append(f"Material modifier applied for '{material_type}'.")
    return {"base_price": base_price, "total_price": base_price, "action_log": state['action_log']}
