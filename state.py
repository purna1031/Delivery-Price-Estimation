from typing import TypedDict, List
class GraphState(TypedDict):
    """
    Represents the state of our graph.
    
    Attributes:
        ticket_id: A unique identifier for the delivery request.
        user_id: The ID of the user making the request.
        inputs: The original dictionary of user inputs.
        price_attempts: Number of times a price calculation has been attempted.
        base_price: The initial price before modifiers.
        total_price: The final calculated price.
        action_log: A list of actions taken during the workflow.
        error_message: A message describing a failure, if any.
    """
    ticket_id: str
    user_id: str
    inputs: dict
    price_attempts: int
    base_price: float
    total_price: float
    action_log: List[str]
    error_message: str