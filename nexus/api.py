from fastapi import FastAPI

app = FastAPI(
    title="NEXUS AI",
    description="Open-source AI platform",
    version="0.1.0"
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
    return {
        "status": "healthy"
    }
