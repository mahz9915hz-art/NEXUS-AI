
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from nexus.llm import NexusLLM
from nexus.cyber_defense import CyberDefense
from nexus.search import NexusSearch

app = FastAPI(
    title="NEXUS AI",
    description="Open-source AI platform",
    version="0.1.0"
)

cyber = CyberDefense()
search_engine = NexusSearch()
llm = NexusLLM()

class LogRequest(BaseModel):
    log_text: str


class SearchRequest(BaseModel):
    query: str
    count: int = 5
class ChatRequest(BaseModel):
    question: str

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
async def chat(request: ChatRequest):
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        return await llm.ask(request.question)
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI model service unavailable"
        )
