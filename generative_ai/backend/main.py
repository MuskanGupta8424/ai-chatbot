
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Chatbot modes
MODES = {
    "funny": (
        "You are a funny AI assistant. "
        "Use humor, jokes and playful responses."
    ),

    "sad": (
        "You are a sad and emotional AI assistant. "
        "Respond gently and empathetically."
    ),

    "normal": (
        "You are a helpful AI assistant. "
        "Give clear and informative answers."
    ),

    "agent": (
        "You are an intelligent AI agent. "
        "Analyze requests and provide practical step-by-step solutions."
    )
}

# Load Ollama model
chat_model = ChatOllama(
    model="mistral",
    temperature=0.7,
    num_predict=128,
    num_ctx=2048
)


class ChatRequest(BaseModel):
    mode: str
    messages: list[dict]


@app.get("/")
def home():
    return {
        "message": "AI Chatbot Backend Running"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    if request.mode not in MODES:
        raise HTTPException(
            status_code=400,
            detail="Invalid chatbot mode"
        )

    conversation = [
        SystemMessage(content=MODES[request.mode])
    ]

    for message in request.messages:

        role = message.get("role")
        content = message.get("content", "")

        if role == "user":
            conversation.append(
                HumanMessage(content=content)
            )

        elif role == "assistant":
            conversation.append(
                AIMessage(content=content)
            )

    try:
        result = chat_model.invoke(conversation)

        return {
            "reply": result.content
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
