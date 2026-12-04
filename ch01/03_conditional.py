from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END, START

class InventoryState(TypedDict):
    product: str 
    requested: int 
    available: int 
    status: str
    message: str 


build = StateGraph(InventoryState)

def check_inventory(state:InventoryState):
    print('checking inventory...')

    return {"status":"checked"}

def route_order(state:InventoryState) ->Literal["approve", "reject"]:
    if state["requested"] > state["available"]:
        return "reject"
    return "approve"

def approve_order(state:InventoryState):
    return {
        "status":"approved",
        "message":"Your Order has been APPROVED"
    }

def reject_order(state:InventoryState):
    return {
        "status": "rejected",
        "message": "You order was REJECTED"
    }

build.add_node("checker", check_inventory)
# build.add_node("route",route_order)
build.add_node("approved_node", approve_order)
build.add_node("rejected_node", reject_order)

build.add_edge(START, "checker")
build.add_conditional_edges(
    "checker",
    route_order,{
        "reject": "rejected_node",
        "approve": "approved_node"
    }
    )

build.add_edge("approved_node", END)
build.add_edge("rejected_node", END)

graph = build.compile()

initial = {
    "product": "Computer Accessories", 
    "requested": 10, 
    "available": 10, 
}

response = graph.invoke(initial)

print(response)