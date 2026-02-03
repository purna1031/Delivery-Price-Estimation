from state import GraphState
from database import calculate_distance_api

def distance_calculation_node(state: GraphState) -> GraphState:
    """Calculates the distance using an external API."""
    distance = state['inputs'].get('distance')
    
    calculated_distance = calculate_distance_api(distance)
    
    if calculated_distance is None:
        return {"error_message": "Failed to calculate distance via API."}

    state['inputs']['distance'] = calculated_distance
    state['action_log'].append(f"Distance calculated via API: {calculated_distance} km.")
    return {"inputs": state['inputs'], "action_log": state['action_log']}