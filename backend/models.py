from pydantic import BaseModel

class IssueRequest(BaseModel):
    issue_text: str

class IssueResponse(BaseModel):
    department: str
    message: str
    next_question: str
