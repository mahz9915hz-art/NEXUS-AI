
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

from nexus.cyber_defense import CyberDefense
from nexus.search import NexusSearch
from nexus.llm import NexusLLM
from nexus.knowledge import NexusKnowledge
from nexus.sessions import NexusSessions
from nexus.auth import create_access_token, verify_access_token
from nexus.users import NexusUsers


app = FastAPI(
    title="NEXUS AI",
    description="Open-source AI platform",
    version="0.1.0"
)

cyber = CyberDefense()
search_engine = NexusSearch()
knowledge = NexusKnowledge()
llm = NexusLLM()
sessions = NexusSessions()
users = NexusUsers()

security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    payload = verify_access_token(credentials.credentials)

    if not payload or not payload.get("sub"):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = users.get_user(payload["sub"])

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


class LogRequest(BaseModel):
    log_text: str


class SearchRequest(BaseModel):
    query: str
    count: int = 5


class KnowledgeRequest(BaseModel):
    title: str
    content: str
    source: str


class KnowledgeSearchRequest(BaseModel):
    keyword: str


class ChatRequest(BaseModel):
    question: str
    session_id: str
    
class RegisterRequest(BaseModel):
    username: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


@app.post("/auth/register")
def register(request: RegisterRequest):
    try:
        user = users.register(
            request.username,
            request.password
        )

        token = create_access_token(user["id"])

        return {
            "message": "Account created successfully",
            "user": user,
            "access_token": token,
            "token_type": "bearer"
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="Authentication service is not configured"
        )
        
@app.post("/auth/login")
def login(request: LoginRequest):
    user = users.authenticate(
        request.username,
        request.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    try:
        token = create_access_token(user["id"])

        return {
            "message": "Login successful",
            "user": user,
            "access_token": token,
            "token_type": "bearer"
        }

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="Authentication service is not configured"
        )



@app.get("/")
def home():
    return {
        "name": "NEXUS AI",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/sessions")
def create_session(
    current_user: dict = Depends(get_current_user)
):
    session_id = sessions.create(current_user["id"])

    return {
        "session_id": session_id,
        "status": "created"
    }


    return {
        "session_id": session_id,
        "status": "created"
    }


@app.get("/cyber/status")
def cyber_status():
    return cyber.status()


@app.post("/cyber/analyze-log")
def analyze_log(request: LogRequest):
    return cyber.analyze_log(request.log_text)


@app.post("/search")
async def web_search(request: SearchRequest):
    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty"
        )

    try:
        return await search_engine.search(
            request.query,
            request.count
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Search service unavailable"
        )


@app.post("/chat")
async def chat(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user)
):
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    if not sessions.exists(
        request.session_id,
        current_user["id"]
    ):
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    sessions.add_message(
        request.session_id,
        current_user["id"],
        "user",
        request.question
    )

    context = sessions.get_messages(
        request.session_id,
        current_user["id"],
        limit=11
    )[:-1]

    try:
        result = await llm.ask(
            request.question,
            context=context
        )

        if "answer" in result:
            sessions.add_message(
                request.session_id,
                current_user["id"],
                "assistant",
                result["answer"]
            )

        return {
            "session_id": request.session_id,
            "result": result
        }

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI model service unavailable"
        )

    

@app.post("/knowledge/add")
def add_knowledge(
    request: KnowledgeRequest,
    current_user: dict = Depends(get_current_user)
):
    if not request.title.strip() or not request.content.strip():
        raise HTTPException(
            status_code=400,
            detail="Title and content cannot be empty"
        )

    return knowledge.add_document(
        request.title,
        request.content,
        request.source
    )


@app.post("/knowledge/search")
def search_knowledge(
    request: KnowledgeSearchRequest,
    current_user: dict = Depends(get_current_user)
):
    if not request.keyword.strip():
        raise HTTPException(
            status_code=400,
            detail="Search keyword cannot be empty"
        )

    results = knowledge.search(request.keyword)

    return {
        "count": len(results),
        "results": results
    }
