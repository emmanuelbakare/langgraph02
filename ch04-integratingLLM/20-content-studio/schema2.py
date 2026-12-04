import operator 
from typing import TypedDict, Annotated
from pydantic import BaseModel, Field, ConfigDict

class ContentReview(BaseModel):
    model_config = ConfigDict(extra="forbid")
    score: int = Field(gt=1, le=10, description="Content Quality from 1 to 10")
    approved: bool = Field(description="Whether the article meets requirements")
    feedback: str = Field(description="Constructive feedback")
    strengths: list[str] = Field(description="What works well")
    improvements: list[str] = Field(description="Corrections or additions needed")

class ContentState(TypedDict):
    topic: str
    audience: str
    word_count: int
    draft: str
    score: int
    approved: bool 
    feedback: str
    strenghts: list[str]
    improvements: list[str]
    revision_count: int
    max_revisions: int
    min_review_score: int
    status: str
    history: Annotated[list[str], operator.add]
