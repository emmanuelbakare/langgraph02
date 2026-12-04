# Instead of 
# class SupportState(MessagesState):
#     department:str 

# you can do 

# class SupportState(TypedDict):
#     messages: Annotated[list[AnyMessage], add_messages]
#     department:str

# the "messages: Annotated[list[AnyMessage], add_messages]" does the same thing as MessagesState

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, MessagesState, START, END, add_messages
from langchain_core.messages import AnyMessage, HumanMessage, AIMessage

class SupportState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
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