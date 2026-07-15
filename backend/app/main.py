from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.graph.workflow import run_agent

from app.database import Base, engine
import app.models

from app.routers.interactions import router as interaction_router

app = FastAPI(
    title="AI First CRM",
    version="1.0.0",
    description="Healthcare Professional CRM Backend"
)

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(interaction_router)


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "AI First CRM Backend Running 🚀"
    }

class ChatRequest(BaseModel):
    message: str
    form_data: dict = {}


@app.post("/chat")
def chat(request: ChatRequest):

    result = run_agent(
        request.message,
        request.form_data
    )

    return {
        "response": result["response"],
        "form_data": result.get("form_data", {})
    }