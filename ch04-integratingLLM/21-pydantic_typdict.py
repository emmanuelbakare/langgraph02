from typing import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from dotenv import load_dotenv

load_dotenv()



class ArticleReview(BaseModel):
    score: int = Field(ge=1, le=10, description="Score the article from 1 to 10")
    approved:bool = Field(description="approve if the score is greater than 8")
    feedback:str = Field(description="Give feedback on what needs to be improved on")

class ArticleState(TypedDict):
    topic : str 
    draft: str 
    review: ArticleReview

llm = ChatOpenAI(model="gpt-4.1-mini") # use this to create draft
# llm = ChatDeepSeek(
#     model="deepseek-flash",
#     extra_body={
#         "thinking": {
#             "type":"disabled"
#         }
#     })
llm_reviewer = llm.with_structured_output(ArticleReview) # use this to review the draft

#article generate node
def create_draft(state:ArticleState):
    draft = llm.invoke(f"Write a short article on {state['topic']}")
    return {
        "draft":draft.content
    }

def review_article(state:ArticleState):

    prompt = f"""
        Review this article and give it a score between 1 to 10
        approve the content if it as a score >= 8.
        Article:
        {state['draft']}
    """

    review = llm_reviewer.invoke(prompt)

    return {"review":review}


build = StateGraph(ArticleState)
build.add_node("create",create_draft)
build.add_node("review",review_article)

build.add_edge(START, "create")
build.add_edge("create", "review")
build.add_edge("review", END)

graph = build.compile()

response = graph.invoke(
    {
        "topic": " Artificial Intelligence"
    }
)

reviewed = response["review"]
print()

print("ARTICLE::\n",response['draft'])
print("\nREVIEW")
print("SCORE:", reviewed.score)
print("Approved: ",reviewed.approved)
print("FEEDBACK: ", reviewed.feedback)
