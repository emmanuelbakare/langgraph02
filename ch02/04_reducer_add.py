from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END, START
import operator

class OrderState(TypedDict):
    product: str
    status: str 
    history: Annotated[list[str], operator.add]
    step: Annotated[int, operator.add]

build = StateGraph(OrderState)

def validate_order(state:OrderState):
    return {
        "status": "validated",
        "history":["Order Validated"],
        "step": 1
    } 

def process_payment(state:OrderState):
    return {
        "status": "Processed",
        "history": ["Payment Processed"],
        "step": 1
    }

def  ship_order(state:OrderState):
    return {
        "status":"Shipped",
        "history": ["Order Shipped"],
        "step": 1
    }


build.add_node("validate", validate_order)
build.add_node("payment", process_payment)
build.add_node("ship", ship_order)

build.add_edge(START, "validate")
build.add_edge("validate","payment")
build.add_edge("payment","ship")
build.add_edge("ship",END)

graph = build.compile()

response = graph.invoke({
    "product":" Computer Laptop",
    "history":[]
})


print("Product:", response["product"])
print("Total Steps : ",response["step"])
print()
print("====History====")

for item in response["history"]:
    print(f"\t-  {item}")

