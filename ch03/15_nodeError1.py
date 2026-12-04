from typing import TypedDict
from langgraph.graph import StateGraph, START, END 
from langgraph.errors import NodeError


class MathState(TypedDict):
    numerator: float
    denominator: float
    result : float | None 
    status: str 
    error_message: str 


def divideNumber(state:MathState):
    result = state['numerator'] / state['denominator']

    return {
        "result":result,
        "status": "success"
    }

def division_error_handler(state:MathState, error:NodeError):
    print("Error in Node", error.node)
    print("Reason:", error.error)

    return {
        "result":None,
        "status": "failed",
        "error_message": str(error.error)
    }

build = StateGraph(MathState)
build.add_node(
    "divider",
    divideNumber,
    error_handler=division_error_handler
)

build.add_edge(START, "divider")
build.add_edge("divider", END)

agent = build.compile()

response = agent.invoke({
    "numerator":15.0,
    "denominator":0
})
print(f"{response['numerator']} / {response['denominator']} = {response['result']}")
print(response)

