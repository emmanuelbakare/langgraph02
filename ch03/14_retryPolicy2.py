from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import RetryPolicy
from langgraph.runtime import Runtime

class AgentState(TypedDict):
    error_type:str
    result: str 

def process_request(state:AgentState, runtime:Runtime):
    attempts = runtime.execution_info.node_attempt
    print(f"Number of Attempts: {attempts}")

    if state['error_type']=="network":
        raise ConnectionError("Network Disconnected")

    if state["error_type"]=="timeout":
        raise TimeoutError("Request Timed out")

    if state["error_type"]=="invalid":
        raise ValueError("Invalid Customer ID")

    return {
        "result": "Request Completed"
    }

build = StateGraph(AgentState)
build.add_node(
    "request",
    process_request,
    retry_policy=RetryPolicy(
        max_attempts=3,
        initial_interval=0.5,
        jitter = False,
        retry_on= (ConnectionError, TimeoutError)
    )
)

build.add_edge(START, "request")
build.add_edge("request",  END)

agent = build.compile()

# if error_type is "invalid" , retry policy will not be run because the retry only retries when the error are ConectionError, or TimeoutError
# the retry happens if error_type is either "timeout" or "network" as indicated in Policy retry_on parameter
try:
    response = agent.invoke({
        "error_type":"invalid", # "timeout" or "network"
        "result":""
    })
    print("Response:", response)
except Exception as error:
    print("Final Error: ",type(error).__name__, str(error))