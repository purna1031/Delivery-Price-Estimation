import os
from state import GraphState
from langgraph.graph import StateGraph, END
import uuid
from database import create_request_entry
from tools.notifications import send_email_notification
from nodes.distance_node import distance_calculation_node
from nodes.material_node import material_price_node
from nodes.urgency_node import urgency_node
from nodes.weight_node import weight_volume_node
from nodes.notification_node import notification_node
from nodes.location_node import location_node
from nodes.final_price import final_price_node
from nodes.escalation_node import escalation_node
from nodes.further_node import should_continue


def user_input_node(state: GraphState) -> GraphState:
    inputs = state['inputs']
    user_id = inputs.get('user_id', 'default_user')
    ticket_id = f"D-{uuid.uuid4().hex[:6].upper()}"
    create_request_entry(ticket_id, user_id, inputs)

    return {
        "ticket_id": ticket_id,
        "user_id": user_id,
        "price_attempts": state.get('price_attempts', 0) + 1,
        "action_log": ["User input received and ticket created."],
        "error_message": None  # Clear errors on retry
    }


# the Graph

workflow = StateGraph(GraphState)

# Add nodes
workflow.add_node("userInput", user_input_node)
workflow.add_node("calculateDistance", distance_calculation_node)
workflow.add_node("calculateMaterialPrice", material_price_node)
workflow.add_node("applyUrgency", urgency_node)
workflow.add_node("applyWeight", weight_volume_node)
workflow.add_node("applyLocation", location_node)
workflow.add_node("calculateFinalPrice", final_price_node)
workflow.add_node("notifyUser", notification_node)
workflow.add_node("escalate", escalation_node)

# Set the entry point
workflow.set_entry_point("userInput")

# Add edges
workflow.add_edge("userInput", "calculateDistance")

# Add a conditional edge for potential API failures
workflow.add_conditional_edges(
    "calculateDistance",
    should_continue,
    {
        "continue": "calculateMaterialPrice",
        "escalate": "escalate",
    }
)

workflow.add_edge("calculateMaterialPrice", "applyUrgency")
workflow.add_edge("applyUrgency", "applyWeight")
workflow.add_edge("applyWeight", "applyLocation")
workflow.add_edge("applyLocation", "calculateFinalPrice")
workflow.add_edge("calculateFinalPrice", "notifyUser")
workflow.add_edge("notifyUser", END)
workflow.add_edge("escalate", END)

# Compile the graph
app = workflow.compile()

# Helper to run the graph 
def run_graph(user_inputs: dict):
    """Function to invoke the compiled graph with user inputs."""
    initial_state = {"inputs": user_inputs}
    final_state = app.invoke(initial_state)
    return final_state