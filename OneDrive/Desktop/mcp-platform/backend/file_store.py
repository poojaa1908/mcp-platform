import json, os, uuid

BASE = "backend/data"
USERS = f"{BASE}/users.json"
CHATS = f"{BASE}/chats.json"
SESSIONS = f"{BASE}/sessions.json"

os.makedirs(BASE, exist_ok=True)

def _load(path, default):
    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump(default, f)
    with open(path) as f:
        return json.load(f)

def _save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def get_users(): return _load(USERS, {})
def save_users(d): _save(USERS, d)

def get_chats(): return _load(CHATS, {})
def save_chats(d): _save(CHATS, d)

def get_sessions(): return _load(SESSIONS, {})
def save_sessions(d): _save(SESSIONS, d)

def new_chat(user):
    chats = get_chats()
    cid = str(uuid.uuid4())
    chats[cid] = {"user": user, "messages": []}
    save_chats(chats)
    return cid
