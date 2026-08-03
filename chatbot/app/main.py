from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse
from app.service import generate_response

app = FastAPI(title="Guru Tech Chatbot", version="1.0.0")

FALLBACK_MESSAGE = "I'm temporarily unable to respond. Please try again shortly or contact us directly."


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    history = [{"role": m.role, "content": m.content} for m in request.history]
    result = await generate_response(request.message, history)

    if result is None:
        return ChatResponse(response=FALLBACK_MESSAGE, error=True)
    return ChatResponse(response=result)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "chatbot"}
