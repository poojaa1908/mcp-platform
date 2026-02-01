from fastapi import FastAPI, Request, Response
from common_models import ChatRequest, ChatResponse
from guardrails import check
from intent_mcp import detect_intents
from file_store import *
import text_mcp, math_mcp, time_mcp
import uuid

app = FastAPI()

WORKERS = {
    "TEXT": text_mcp.run,
    "MATH": math_mcp.run,
    "TIME": time_mcp.run
}

@app.post("/login")
def login(data: dict, response: Response):
    users = get_users()
    u, p = data["username"], data["password"]

    if u not in users:
        users[u] = p
        save_users(users)

    if users[u] != p:
        return {"error": "Invalid credentials"}

    sessions = get_sessions()
    sid = str(uuid.uuid4())
    sessions[sid] = u
    save_sessions(sessions)

    response.set_cookie("session_id", sid, httponly=True)
    return {"message": "Logged in"}

@app.post("/chat/new")
def new_chat_api(request: Request):
    sid = request.cookies.get("session_id")
    sessions = get_sessions()
    if sid not in sessions:
        return {"error": "Not logged in"}

    chat_id = new_chat(sessions[sid])
    return {"chat_id": chat_id}

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, request: Request):
    sid = request.cookies.get("session_id")
    sessions = get_sessions()
    if sid not in sessions:
        return ChatResponse(chat_id="", response="Not logged in")

    user = sessions[sid]

    allowed, reason = check(req.message)
    if not allowed:
        return ChatResponse(
            chat_id=req.chat_id or "",
            response="",
            blocked=True,
            reason=reason
        )

    chat_id = req.chat_id or new_chat(user)
    chats = get_chats()

    intents = detect_intents(req.message)
    outputs = [WORKERS[i](req.message) for i in intents]
    final = " | ".join(outputs)

    chats[chat_id]["messages"].append({
        "user": req.message,
        "bot": final
    })
    save_chats(chats)

    return ChatResponse(chat_id=chat_id, response=final)

@app.get("/chat/{chat_id}")
def history(chat_id: str, request: Request):
    sid = request.cookies.get("session_id")
    sessions = get_sessions()
    chats = get_chats()

    if sid not in sessions:
        return {"error": "Not logged in"}

    return chats.get(chat_id, {})
