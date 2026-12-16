from fastapi import FastAPI
from pydantic import BaseModel
from nexus.cyber_defense import CyberDefense

app = FastAPI(
    title="NEXUS AI",
    description="Open-source AI platform",
    version="0.1.0"
)

cyber = CyberDefense()


class LogRequest(BaseModel):
    log_text: str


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
    
