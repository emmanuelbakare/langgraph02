from typing import TypedDict
from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import HumanMessage, AIMessage

class SupportState(MessagesState):
    department:str 

def classify_department(state:SupportState):
    message = state["messages"][-1].content.lower()

    if "payment" in message or "refund" in message:
        department = "billing"
    else:
        department = "general"

    return {
        "department":department
    }

def generate_response(state:SupportState):
    return {
        "messages":[
            AIMessage(content=f"Your message have been sent to {state['department']} department")
        ]
    }

build = StateGraph(SupportState)

build.add_node("classify", classify_department)
build.add_node(generate_response)

build.add_edge(START, "classify")
build.add_edge("classify", "generate_response")
build.add_edge("generate_response", END)

agent = build.compile()

first_message = {
    "messages":[
        HumanMessage(content=f"When is the last day of the programme")
    ]
}

response = agent.invoke(first_message)

for message in response['messages']:
    print(f"{message.type} - {message.content}")