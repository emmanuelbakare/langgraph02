from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END 

class VerificationState(TypedDict):
    attempts: int 
    verified: str
    status: str 

def verify(state:VerificationState):
    attempts = state['attempts'] + 1
    verified = attempts >= 3
    print(f"Verified attempts {attempts}")
    return {
        "attempts": attempts,
        "verified": verified
    }

def should_continue(state:VerificationState)-> Literal["retry","finish"]:
    if state['attempts'] >= 5:
        return "finish"
    if state['verified']:
        return "finish"
    return "retry"

def finish(state:VerificationState):
    status = "verified" if state['verified'] else "verification failed"
    print("Attemps made for verification:", state["attempts"])

    return {"status": status}


build = StateGraph(VerificationState)
build.add_node("verify", verify)
build.add_node("finish", finish)

build.add_edge(START,"verify")
build.add_conditional_edges("verify",
                            should_continue,
                            {
                                "finish":"finish",
                                "retry": "verify"
                            })
build.add_edge("finish", END)
agent = build.compile()

response = agent.invoke({
    "attempts": 0,
    "status":"",
    "verified":False
})

print(f"FINAL STATE: {response}")