from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_deepseek import ChatDeepSeek
from pydantic import BaseModel, Field, ConfigDict

load_dotenv()

class ContentReview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    score: int = Field(ge=1, le=10, description="overall content quality score from 1 to 10")
    approved: bool = Field(description="Whether content meets the approval criteria")
    feedback: str = Field(description="Brief review decision")
    strengths: list[str]= Field(description="Positive qualities")
    improvements:list[str] = Field(description="Specific Improvement")


article = """Time management helps people achieve their goals.
Planning daily activities can improve productivity.
A schedule helps with priorities."""

llm = ChatOpenAI(model="gpt-4.1-mini")
# llm =  ChatDeepSeek(
#     model="deepseek-flash",
#     extra_body={
#         "thinking": {
#             "type": "disabled"
#         }
#     }
# )

reviewer = llm.with_structured_output(ContentReview, method="json_schema")
# reviewer = llm.with_structured_output(ContentReview, method="function_calling") # for deepseek
system_prompt = """ 
    You are a professional content reviewer. Score clarity, practical value, structure, accuracy, and
    actionability from 1 to 10. Approve only for scores >= 8 with no significant unresolved issues."),
"""

if __name__ == "__main__":
    
    result = reviewer.invoke([
        ("system",system_prompt ),
        ("human",f"Review this article: \n\n {article}")
    ])
    print()
    print(f"Score: {result.score}")
    print(f"Approved :  {result.approved}")
    print(f"Feedback : {result.feedback}")
    print(f"Strengths: {result.strengths}")
    print(f"Improvements: {result.improvements}")
    print()
    print()
    print("Model Config\n", result.model_config)