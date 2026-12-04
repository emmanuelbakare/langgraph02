from langchain_deepseek import ChatDeepSeek
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage

load_dotenv()

llm = ChatDeepSeek(model="deepseek-flash")

messages = [SystemMessage(content="You are an AI assistant")]



while True:
    typed_str = input("Human: ")

    if not typed_str.strip():
        print("Exiting...")
        break
    messages.append(HumanMessage(content=typed_str))
    response = llm.invoke(messages)
    ai_response = response.content
    print("AI:",ai_response)
    messages.append(AIMessage(content=ai_response))