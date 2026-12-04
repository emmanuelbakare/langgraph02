from langchain_openai import ChatOpenAI
from .config1 import Settings
from .models3 import ContentReview 

def create_models(settings:Settings):
    creative_llm = ChatOpenAI(
        model = settings.model,
        temperature=0.7,
        timeout=settings.timeout,
        max_retries=0
    )

    review_llm = ChatOpenAI(
        model = settings.model,
        temperature= 0,
        timeout=settings.timeout,
        max_retries=0
    )

    structured_review = review_llm.with_structured_output(
        ContentReview, method="json_schema"
    )

    return creative_llm, structured_review