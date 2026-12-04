from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import RetryPolicy
from langgraph.errors import NodeError
from langgraph.runtime import Runtime


class APIState(TypedDict):
    response: str
    status : str 
    error_message: str 

def call_api(state:APIState, runtime:Runtime):
    attempts = runtime.execution_info.node_attempt
    print("Attempts: ", attempts)

    #simulate failed connection
    raise ConnectionError("Error Connecting to API")

def api_error_handler(state:APIState, error:NodeError):
    print("Node Name:", error.node)
    print("Error Message: ", error.error)

    return {
        "response":"Service Currently Unavailable",
        "status": "failed",
        "error_message": str(error.error)
    }

build = StateGraph(APIState)

build.add_node("buildapi",
               call_api,
               retry_policy=RetryPolicy(
                   max_attempts=3,
                   initial_interval= 1,
                   backoff_factor=1.0,
                   jitter=False,
                   retry_on=ConnectionError
               ),
               error_handler=api_error_handler)

build.add_edge(START, "buildapi")
build.add_edge("buildapi", END)

agent = build.compile()

try:
    response = agent.invoke({
        "response":"",
        "status":"pending",
        "error_message":""
    })
    print(response)
except Exception as error:
    print("More Error", error.error)

