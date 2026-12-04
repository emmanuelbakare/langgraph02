# langgraph provide a means to break out of an endless graph loop using GraphRecursionError in langgraph.errors
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.errors import GraphRecursionError

class LoopState(TypedDict):
    counter: int 

def increment(state:LoopState):
    counter = state['counter'] + 1
    print("Counter :",counter)
    return {"counter":counter}

build = StateGraph(LoopState)
build.add_node(increment)
build.add_edge(START,"increment")
build.add_edge("increment", "increment") # this creates an endless look that keeps running the increment node
build.add_edge("increment", END)

agent =build.compile()

try:
    response = agent.invoke(
        {"counter": 0},
        config={"recursion_limit":5})

    print("Total : ",response["counter"])
except RecursionError as e:
    print("Graph Stopped: Recursion Limit Reached")


