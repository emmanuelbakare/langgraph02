from typing import TypedDict
from langgraph.graph import StateGraph, END, START, MessagesState
from langchain_core.messages import AIMessage, HumanMessage


build = StateGraph(MessagesState)

def customer_support(state:MessagesState):
    last_message = state["messages"][-1].content
    return {
        "messages":[
            AIMessage(content=f"I can see your message as shown\n\t '{last_message}'")
        ]
    }


build.add_node("customer",customer_support)

build.add_edge(START, "customer")

agent = build.compile()

first_message = {
    "messages":[
        HumanMessage(content="Where is my order")
    ]
}

response = agent.invoke(first_message)

# print(response)

for message in response["messages"]:
    print(f"{message.type} - {message.content}")