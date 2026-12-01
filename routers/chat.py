from fastapi import APIRouter, Depends
from dependencies import get_session_store
from schemas import ChatRequest, ChatResponse
router = APIRouter(prefix="/chat", tags=["Chat"])
@router.post("/", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    sessions: dict = Depends(get_session_store)
):
    history = sessions.setdefault(request.session_id, [])
    history.append(f"User: {request.message}")
    reply = f"You said: {request.message}"
    history.append(f"Bot: {reply}")
    return ChatResponse(
        reply=reply,
        history=history
    )
@router.get("/history/{session_id}")
async def get_history(
    session_id: str,
    sessions: dict = Depends(get_session_store)
):
    return {
        "session_id": session_id,
        "history": sessions.get(session_id, [])
    }
@router.delete("/history/{session_id}")
async def delete_history(
    session_id: str,
    sessions: dict = Depends(get_session_store)
):
    existed = session_id in sessions
    sessions.pop(session_id, None)
    return {
        "message": "History deleted" if existed else "No history found",
        "session_id": session_id
    }