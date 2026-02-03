from state import GraphState
from database import create_escalation_ticket

def escalation_node(state: GraphState) -> GraphState:
    """Handles failures by logging and notifying."""
    ticket_id = state['ticket_id']
    error = state['error_message']
    
    create_escalation_ticket(ticket_id, error)
    
    print(f"ESCALATION: Ticket {ticket_id} failed. Reason: {error}")  
    return {}