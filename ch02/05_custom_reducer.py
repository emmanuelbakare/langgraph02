from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END, START 

def custom_reducer(old_value, new_value):
    return old_value +"|"+ new_value

class StoreState:
    product: str
    status: Annotated[str, custom_reducer]

def packaged(state:StoreState):
    return {
        "status": "Packaged"
    }

def transported(state:StoreState):
    return {
        "status":"Transported"
    }

def delivered(state:StoreState):
    return {
        "status":"Delivered"
    }


build = StateGraph(StoreState)

build.add_node(packaged)
build.add_node(transported)
build.add_node(delivered)

build.add_edge(START,"packaged")
build.add_edge("packaged", "transported")
build.add_edge("transported","delivered")
build.add_edge("delivered", END)

agent = build.compile()
response = agent.invoke({
    "product":"Milk",
    "status":"None"
})

print(f"Product : {response['product']}\n")
print("Status\n========")
print(response["status"])