from typing import Optional
from pydantic import BaseModel, field_validator

class InterviewQuestionRequest(BaseModel):
    role: str
    level: Optional[str] = "beginner"

    @field_validator('role')
    def valid_role(cls, v):
        if v not in ['Data Scientist', 'ML Engineer', 'Data Analyst']:
            raise ValueError(f'Invalid role: {v}')
        return v

    @field_validator('level')
    def valid_level(cls, v):
        if v not in ['beginner', 'intermediate', 'advanced']:
            raise ValueError(f'Invalid level: {v}')
        return v


class InterviewAnswerRequest(BaseModel):
    question: str ="What is AI?"
    answer: str ="Ai is a Tool"


