'''
this implement fan in fan out by first generate a draft part of a topic then generate a grammer, 
technical and SEO review of the draft at the same time
'''

from langchain_deepseek import ChatDeepSeek
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END, START
from typing import TypedDict, NotRequired
from dotenv import load_dotenv

load_dotenv()

# llm = ChatDeepSeek(model="deepseek-flash")
llm = ChatOpenAI(model="gpt-4.1-mini")

class ArticleState(TypedDict):
    topic: str
    draft: NotRequired[str]
    grammer_review: NotRequired[str]
    technical_review: NotRequired[str]
    seo_review: NotRequired[str]
    final_article: NotRequired[str]
    summary: NotRequired[str]


def create_draft (state:ArticleState):
    prompt =f"""
        Create an articulate but concise article on this topic.

        topic:
        {state['topic']}
    """

    result = llm.invoke(prompt)
    return {"draft":result.content}

def grammer_review(state:ArticleState):
    prompt = f"""Carry out a grammatic review of this article.
    Article:
    {state['draft']}"""

    print("Generating GRAMMER review...")
    
    result = llm.invoke(prompt)

    return { "grammer_review":result.content}

def technical_review(state:ArticleState):
    prompt = f"""Carry out a technical review of this article.
    Article:
    {state['draft']}"""
    print("Generating TECHNICAL review...")
    result = llm.invoke(prompt)

    return { "technical_review":result.content}


def seo_review(state:ArticleState):
    prompt = f"""Carry out an SEO review of this article.
    Article:
    {state['draft']}"""
    print("Generating SEO review...")
    result = llm.invoke(prompt)

    return { "seo_review":result.content}


def final_article(state:ArticleState):
    prompt= f"""
    the Article below carried out a Grammatic, Technical and SEO review.
    Based on this reviews, can you rewrite the article to capture all suggestion and articulates.

    Article:
    {state['draft']}

    Grammer Review:
    {state['grammer_review']}

    Technical Review:
    {state['technical_review']}

    SEO Review:
    {state['seo_review']}

"""
    print("Generating Final Article...")
    result = llm.invoke(prompt)

    return {
        "final_article":result.content
    }

def  summary(state:ArticleState):
    
    final_summary = f"""
            ARTICLE GENERATION\n===============================
            Article:
                {state['draft']}
            
                Grammer Review:
                {state['grammer_review']}
            
                Technical Review:
                {state['technical_review']}
            
                SEO Review:
                {state['seo_review']}
    
                Final Article:
                {state['final_article']}
            
    
        """
    return  { "summary":final_summary}

     


builder= StateGraph(ArticleState)

builder.add_node("draft", create_draft)
builder.add_node("grammer", grammer_review)
builder.add_node("technical", technical_review)
builder.add_node("seo", seo_review)
builder.add_node("final", final_article)
builder.add_node("summary", summary)

builder.add_edge(START, "draft")
for node in ["grammer", "technical","seo"]:
    builder.add_edge("draft", node)

builder.add_edge(["grammer", "technical","seo"],"final")
builder.add_edge("final","summary")
builder.add_edge("summary", END)

graph = builder.compile()

response =graph.invoke({
    "topic":"Artificial Intelligence"
})

print(response['summary'])
