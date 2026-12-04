from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END, START

class TicketState(TypedDict):
    ticket_id: int
    message: str
    department: str 
    response: str 

def classify_ticket(state:TicketState):

    message = state["message"].lower()
    if any(word in message for word in ["refund", "invoive", "payment"]):
        department = "billing"

    elif any(word in message for word in ["error","bug","crash"]):
        department = "technical"

    elif any(word in message for word in ["price","purchase","buy"]):
        department = "sales"
    else:
        department = "general"

    return {
        "department": department
    }

def route_ticket(state:TicketState)->Literal["billing","technical","sales","general"]:
    return state["department"]


def  billing_support(state:TicketState):
    return {
        "response":"Billing Team will review your request"
    }

def  technical_support(state:TicketState):
    return {
        "response":"The Technical team will investigate the issue"
    }

def  sales_support(state:TicketState):
    return {
        "response":"The Sales team will contact you"
    }

def  general_support(state:TicketState):
    return {
        "response":"General support will assist you."
    }

build = StateGraph(TicketState)

build.add_node("classify", classify_ticket)
build.add_node("billing", billing_support)
build.add_node("technical", technical_support)
build.add_node("sales",sales_support)
build.add_node("general", general_support)

department =["billing","technical","sales","general"]
build.add_edge(START,"classify")
build.add_conditional_edges("classify",
               route_ticket,
               {item:item for item in department}
            #    {
            #       "billing": "billing",
            #       "technical":"technical",
            #       "sales": "sales",
            #       "general":  "general"
            #    }
            )
for item in department:
    build.add_edge(item, END)

agent = build.compile()

tickets = [
    "I need a refund for my order.",
    "The application crashes when I log in.",
    "What is the price of your premium package?",
    "What are your working hours?"
]


for ticket_id, message in enumerate(tickets, start=1):
    response = agent.invoke(
        {
            "ticket_id": ticket_id,
            "message": message,
            "department":"",
            "response":""
        }
    )

    print(f"\nTicket {response['ticket_id']}")
    print("Department:", response["department"])
    print("Response:", response["response"])
