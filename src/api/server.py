
from fastapi import FastAPI
from pydantic import BaseModel
from src.core.engine import handle_prompt

app = FastAPI(title="MCP Enterprise Server")

class ChatRequest(BaseModel):
    prompt: str

@app.post('/chat')
async def chat(req: ChatRequest):
    return {"response": handle_prompt(req.prompt)}
