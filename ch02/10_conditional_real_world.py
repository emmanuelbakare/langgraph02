from typing import TypedDict, Annotated, Literal
from langgraph.graph import StateGraph, START, END 
import operator

class SupportState(TypedDict):
    ticket_id: int
    customer: str
    message: str
    department: str 
    priority: str
    status: str
    response: str

    history: Annotated[list[str], operator.add]
    steps_completed: Annotated[int, operator.add]



def validate_ticket(state:SupportState):

    if state['ticket_id'] < 0:
        raise ValueError("Ticket ID must be positive")

    if not state['customer'].strip():
        raise ValueError("Customer Name cannot be empty")
    
    if not state['message'].strip():
        raise ValueError("Ticket message cannot be empty")

    return {
        "status": "validated",
        "history": ["Ticket Validated"],
        "step_completed": 1
    }


def classify_ticket(state:SupportState):

    message = state["message"].lower()

    if any(word in message for word in ["refund", "invoice", "payment"]):
        department = "billing"

    elif any(word in message for word in ["error","bug","crash"]):
        department = "technical"

    elif any(word in message for word in ["price","purchase","buy"]):
        department = "sales"
    else:
        department = "general"


    if any(word in message for word in ["urgent","immediate","critical"]):
        priority="high"
    else:
        priority = "low"

    return {
        "department": department,
        "priority": priority,
        "history": [
            f"Classified as {department} ({priority} priority)"
        ],
        "steps_completed": 1
    }

def route_ticket(state:SupportState)->Literal["billing","technical","sales","general"]:
    return state["department"]

    