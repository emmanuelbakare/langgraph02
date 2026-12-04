from typing import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END 

class OrderState(TypedDict):
    order_id: int 
    paid: NotRequired[bool]
    available: NotRequired[bool]
    invoice: NotRequired[str]
    status : NotRequired[str]


def verify_payment(state:OrderState):
    print("Verifying payment...")
    return {"paid":True}

def check_inventory(state:OrderState):
    print("Checking Inventory...")
    return {"available": True}

def generate_invoice(state:OrderState):
    print("Generating Invoice")
    return {"invoice": f"INV-{state['order_id']}"}

def confirm_order(state:OrderState):
    if state["paid"] and state['available']:
        return {"status": f"Order {state['order_id']} confirmed"}
    return{"status": "Order Rejected"}

builder = StateGraph(OrderState)

builder.add_node("payment", verify_payment)
builder.add_node("inventory", check_inventory)
builder.add_node("invoice", generate_invoice)
builder.add_node("confirm", confirm_order)

builder.add_edge(START,"payment")
builder.add_edge(START,"inventory")
builder.add_edge("payment","invoice")
builder.add_edge("payment","confirm")
builder.add_edge("inventory","confirm")
builder.add_edge("confirm", END)

graph = builder.compile()

result = graph.invoke({
    "order_id":1021
})

print("Status: ", result['status'])

