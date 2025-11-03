from pydantic import BaseModel, Field
from typing import Optional, List


class FollowupRequest(BaseModel):
    question: str = Field(..., min_length=1, description="The interviewer's original question")
    answer: str = Field(..., min_length=1, description="The candidate's response")
    role: Optional[str] = Field(None, description="Target role/title for context")
    interview_type: Optional[str] = Field(None, description="Interview type for context")

    class Config:
        json_schema_extra = {
            "example": {
                "question": "Tell me about a time you handled conflicting priorities.",
                "answer": "In my last role, we had two urgent client requests. I triaged by impact, aligned stakeholders, and delivered...",
                "role": "Senior Backend Engineer",
                "interview_type": "Behavioral interview"
            }
        }


class FollowupData(BaseModel):
    followup_question: str = Field(..., description="The generated follow-up question")


class FollowupResponse(BaseModel):
    result: str = Field(..., description="Status of the operation")
    message: str = Field(..., description="Human-readable message")
    data: FollowupData = Field(..., description="The generated follow-up question data")

    class Config:
        json_schema_extra = {
            "example": {
                "result": "success",
                "message": "Follow-up question generated.",
                "data": {
                    "followup_question": "Looking back, what would you change about your triage approach?"
                }
            }
        }


class ErrorResponse(BaseModel):
    result: str = Field(default="error", description="Error status")
    message: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Additional error details")
