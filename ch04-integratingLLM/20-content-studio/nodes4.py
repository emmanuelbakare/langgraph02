import logging
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.runnables import Runnable
from .schema2 import ContentReview, ContentState

logger = logging.getLogger(__name__)

def create_node(creative_llm:Runnable, review_llm:Runnable):

    def writer_nodes(state:ContentState):
        logger.info("Generate Article", state['topic'])

        messages = [
            SystemMessage(content=(
                "You are a professional educational content writer. "
                "Write accurate, practical articles with clear headings, "
                "relatable examples and actionable advice. Include an"
                "introduction, body and conclusion. Do not invent statistics "
                "or references."
            )),
            HumanMessage(content=(
                f"Topic: {state['topic']}\n"
                f"Audience: {state['audience']}\n"
                f"Target length: approximately {state['word_count']} words.\n"
                "Write the complete article."
            ))

            
        ]

        response = creative_llm.invoke(messages)
        draft = response.text.strip()
        if not draft:
            raise ValueError("Writer returned empty draft")

        return {
            "draft": draft,
            "status": "drafted",
            "history":["AI generated initial draft"]
        }

    def review_node(state:ContentState):
        logger.info("Reviewing revision=%s", state["revision_count"])
        messages = [
            SystemMessage(content=(
                "You are a strict, constructive editor. Evaluate clarity, "
                "structure, accuracy, practical value and actionability. "
                "Score 1-10; flag unsupported factual claims; return "
                "specific improvements. Approve only if the minimum score "
                "is met and no significant issues remain."
            )),
            HumanMessage(content=(
                f"Topic: {state['topic']}\n"
                f"Audience: {state['audience']}\n"
                f"Target words: {state['word_count']}\n"
                f"Minimum score: {state['min_review_score']}\n\n"
                f"ARTICLE:\n{state['draft']}"
            )),
        ]

        review:ContentReview = review_llm.invoke(messages)
        passed =(
            review.approved  
            and review.score >= state["min_review_score"]
            and not review.improvements
        )

        return {
            "score": review.score,
            "approved": passed,
            "feedback": review.feedback,
            "strengths": review.strengths,
            "improvements": review.improvements,
            "status": "reviewed",
            "history": [(
                f"Review {state['revision_count'] + 1}: "
                f"score={review.score}/10, approved={passed}"
            )]
        }
