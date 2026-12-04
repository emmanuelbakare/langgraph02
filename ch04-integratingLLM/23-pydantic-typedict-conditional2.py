from typing import TypedDict, NotRequired, Literal
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

class TicketClassification(BaseModel):
    category: Literal["billing","technical", "general"]= Field(description="Categories complaints into billing, techical and general category")
    priority: Literal["low","mid","high"]
    summary: str = Field(description="Brief summary of the complaints")

class TicketState(TypedDict):
    complaint: str
    classification: NotRequired[TicketClassification]
    response:NotRequired[str]

llm = ChatOpenAI(model="gpt-4.1-mini")
# llm = ChatDeepSeek(model="deepseek-flash", extra_body={"thinking":{ "type":"disabled"}})

structured_llm = llm.with_structured_output(TicketClassification)

#classify the complaints
def classify_ticket(state:TicketState):
    classification = structured_llm.invoke(f"""
    classify this complaints into categories.
    determine its category, priority and give a summary of the ticket if needed. 
    Complaint:
    {state['complaint']}
    """)

    return {
        "classification":classification
    }

# route to the category specified in  your graph add_conditional_edges
def route_ticket(state:TicketState)->Literal["billing","technical","general"]:
    return state['classification'].category

# after routing to a category, each category will not update the response state i.e respond to the complaints

# billing route
def billing_ticket(state:TicketState):
    return responder(state) 

def technical_ticket(state:TicketState):
    return responder(state)

def genera_ticket(state:TicketState):
    return responder(state)

def responder(state:TicketState):
    department = route_ticket(state)
    prompt= f"""I am support for JIKSYS Solutions Limited. Based on the complaints below 
    can you generate an appropriate {department} response. Complaint: {state['complaint']}"""
    response = llm.invoke(prompt)
    return{
            "response": response.content
        }

build = StateGraph(TicketState)

build.add_node("classifier", classify_ticket)
build.add_node("billing", billing_ticket)
build.add_node("technical", technical_ticket)
build.add_node("general",genera_ticket)

build.add_edge(START, "classifier")
build.add_conditional_edges(
                        "classifier",
                        route_ticket,
                        {
                            "billing":"billing",
                            "technical":"technical",
                            "general":"general"
                        })
build.add_edge("billing", END)
build.add_edge("technical", END)
build.add_edge("general", END)

graph = build.compile()

if __name__=="__main__":
    complaint =input("Enter your complaint: ")
    print("please wait for processing...")
    result = graph.invoke({
        "complaint":complaint
    })

    complaint_class = result.get("classification", None)
    complaint_msg = result.get("complaint","No Complaint")
    complaint_response = result.get("response","No Response")
    print("YOUR COMPLAINT:\n",complaint_msg)
    print()
    print(f"Category : {complaint_class.category}")
    print(f"Priority : {complaint_class.priority}")
    print(f"Summary : {complaint_class.summary}")
    print()
    print(f"Response from {complaint_class.category}: \n {complaint_response} ")

