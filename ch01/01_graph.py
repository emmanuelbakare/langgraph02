from typing import TypedDict
from langgraph.graph import StateGraph, END, START


class CustomerState(TypedDict):
    name: str
    greeting: str 


build = StateGraph(CustomerState)



def greet(state:CustomerState):
    name = state["name"]

    if len(name) > 0:
        return {
            "greeting":f"You are welcome {name}"
        }

build.add_node("customer",greet)

build.add_edge(START, "customer")
build.add_edge("customer", END)

graph = build.compile()

response=graph.invoke({
    "name":"Emmanuel"
})

print(response)

        