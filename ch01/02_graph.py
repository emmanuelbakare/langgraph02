from typing import TypedDict

from langgraph.graph import StateGraph, END, START


class OrderState(TypedDict):
    customer:str
    product:str 
    quantity: int 
    unit_price: float
    total : float
    status: str 
    receipt: str 


def validate_order(state:OrderState):
    if state['quantity'] <1:
        raise ValueError("You must buy at least  1 item")

    if state['unit_price'] < 1:
        raise ValueError("Price of Item must be greater that 1")

    print("Order Validated")

    return {
        "status":"validated"
    }

def calculate_total(state:OrderState):
    total = state['unit_price'] * state['quantity']
    print(f"Total Price is {total:,.2f}")
    return {
        "total": total
    }

def generate_receipt(state:OrderState):
    receipt = (
        f"Customer  : {state['customer']}\n"
        f"Product   : {state['product']}\n"
        f"Quantity  : {state['quantity']}\n"
        f"Total     : {state['total']}\n"
    )

    return  {
        "receipt": receipt
    }

build = StateGraph(OrderState)

build.add_node("validate",validate_order)
build.add_node("total", calculate_total)
build.add_node("receipt", generate_receipt)

build.add_edge(START, "validate")
build.add_edge("validate","total")
build.add_edge("total","receipt")
build.add_edge("receipt", END)

graph = build.compile()
# print(graph.get_graph().draw_mermaid())

def get_product_details(qty:int):
    initials = {
            "customer":"Emmanuel Bakare",
            "product":"Nvidia DGX laptop", 
            "quantity": qty, 
            "unit_price": 3500,
    }

    response = graph.invoke(initials)

    print("RECEIPT")
    print(response["receipt"])

get_product_details(10)

