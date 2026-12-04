from typing import TypedDict, NotRequired, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from dotenv import load_dotenv
from operator import add

load_dotenv()

# llm = ChatOpenAI(model="gpt-4.1-mini")
llm = ChatDeepSeek(model="deepseek-flash")


#overall graph state
class OverallState(TypedDict):
    topics: list[str] 
    summaries: Annotated[list[str], add]
    report:NotRequired[str]

#Individual Worker State
class WorkerState(TypedDict):
    topic: str 

# Dynamic FAN-OUT
def distribute_tasks(state:OverallState):
    if not state["topics"]:
        return "combine"    # if there is no topic in the topic list go to the last node "combine"

    #for each topic use Send to pass the topic to the summary method for execution
    return [
        Send("summarize",{"topic":topic})
           for topic in state['topics']   
           ]

# the summary method works on each topic whichs is captured in using  WorkerState

def summarize(state:WorkerState) -> OverallState:
    print("Summarizing ",state['topic'])

    response = llm.invoke(f"Explain {state['topic']} in two sentences")

    # return the value to OverallState summaries
    return {
        "summaries": [
            f"{state['topic']}\n{response.content}"
        ]
    }

def combine_results(state:OverallState):
    return {
        "report":"\n\n".join(state['summaries'])
    }


builder = StateGraph(OverallState)

builder.add_node("summarize",summarize)
builder.add_node("combine", combine_results)

# dynamic routing 

builder.add_conditional_edges(
    START,
    distribute_tasks,
    ["summarize", "combine"]
)

builder.add_edge("summarize", "combine")
builder.add_edge("combine", END)

graph = builder.compile()

response = graph.invoke({
    "topics":["Django",
        "LangChain",
        "Artificial Intelligence",
        ],
    "summaries": []
})

print(response["report"])