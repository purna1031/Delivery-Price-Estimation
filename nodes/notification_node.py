import os
from state import GraphState
from tools.notifications import send_email_notification
from database import update_request_status

def notification_node(state: GraphState) -> GraphState:
    """Notifies the user with the final price."""
    ticket_id = state['ticket_id']
    total_price = state['total_price']
    user_email = os.getenv("RECIPIENT_EMAIL")
    
    message = f"Your delivery price for ticket {ticket_id} is ${total_price:.2f}."
    
    # Send notifications
    send_email_notification(user_email, f"Delivery Price for {ticket_id}", message)
    
    # Update DB
    update_request_status(ticket_id, total_price, 'completed')
    state['action_log'].append("Notification sent via chatbot/SMS/email.")
    return {"action_log": state['action_log']}