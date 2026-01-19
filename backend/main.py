from fastapi import FastAPI
from pydantic import BaseModel

from graph import process_issue
from db import init_db, save_issue

app = FastAPI(title="AI Civic Issue Assistant")

# DB initialize
init_db()

class IssueRequest(BaseModel):
    issue_text: str

@app.get("/")
def home():
    return {"message": "AI Civic Issue Assistant Backend is running"}

@app.post("/analyze")
def analyze_issue(request: IssueRequest):
    result = process_issue(request.issue_text)
    save_issue(request.issue_text, result["department"])
    return result
