from fastapi import FastAPI

app = FastAPI(
    title="AI-Powered Support Ticket Triage Tool",
    description="Automatically classify, summarize, prioritize, and route customer support tickets.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to the AI-Powered Support Ticket Triage Tool"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "Support Ticket Triage API"
    }