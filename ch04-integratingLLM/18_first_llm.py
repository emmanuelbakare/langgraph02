from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

llm = ChatOpenAI(model="gpt-4.1-mini")

class ContentState(TypedDict):
    topic:str
    draft:str 

def create_draft(state:ContentState):
    messages = [
        SystemMessage(content=(
            "You are a professional content writer."
            "Write clear, practical, engagin articles"
        )),
        HumanMessage(content=f"Write article on {state['topic']}. Use 200 words")
    ]
    response = llm.invoke(messages)

    print("Draft Generated...")

    return {
        "draft": response.text
    }

build = StateGraph(ContentState)
build.add_node("draft", create_draft)

build.add_edge(START, "draft")
build.add_edge("draft", END)

graph = build.compile()

try:
    response = graph.invoke({
        "topic":"Artificial Intelligence"
    })
    print("DRAFT:")
    print(response["draft"])
except Exception as error:
    print(f"Error:", error)