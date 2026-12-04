from typing import TypedDict
from langgraph.graph import StateGraph, START, END 
from langgraph.runtime import Runtime
from langgraph.types import RetryPolicy

class CheckState(TypedDict):
    document: str 
    result : str
    status : str 


def checkDocument(state:CheckState, runtime:Runtime):
    attempt = runtime.execution_info.node_attempt
    print(f"Checking Document - Attempt = {attempt}")

    if attempt < 3:
        raise ConnectionError("Review Service Unavailable")
    return {
        "result":"Document Check Passed",
        "status":"Checked"
        }


build = StateGraph(CheckState)

build.add_node(
    "checker",
    checkDocument,
    retry_policy=RetryPolicy(
        max_attempts= 2,
        initial_interval= 0.1,
        backoff_factor= 1.0,
        jitter=False,
        retry_on=ConnectionError

    )
)

build.add_edge(START, "checker")
build.add_edge("checker", END)

agent = build.compile()

try:
    response = agent.invoke({
        "document":"My Sample Article",
        "result":"",
        "status":"pending"
    })

    print(f"Response: {response}")
except ConnectionError as error:
    print(f"Document check failed", error)