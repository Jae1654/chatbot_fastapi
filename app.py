import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Literal

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

app = FastAPI()

# LLM 초기화 (가장 단순한 형태)
llm = init_chat_model(
    model="gpt-4o-mini",
    temperature=0.7,
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{question}"),
    ]
)

chain = prompt | llm | StrOutputParser()

class ChatTurn(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    message: str
    history: List[ChatTurn] = []


class ChatResponse(BaseModel):
    answer: str


def to_lc_messages(history: List[ChatTurn]):
    msgs = []
    for turn in history:
        if turn.role == "user":
            msgs.append(HumanMessage(content=turn.content))
        else:
            msgs.append(AIMessage(content=turn.content))
    return msgs


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    history_msgs = to_lc_messages(req.history)

    answer = chain.invoke(
        {
            "history": history_msgs,
            "question": req.message,
        }
    )

    return ChatResponse(answer=answer)
