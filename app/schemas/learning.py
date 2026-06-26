from pydantic import BaseModel, field_validator
from typing import List

class LearningPathRequest(BaseModel):
    skill_gaps: List[str] = []
    target_role: str

    @field_validator('skill_gaps')
    def validate_skill_gaps(cls, v):
        if not v:
            raise ValueError('Must provide at least one skill gap')
        return v
    
    @field_validator('target_role')
    def validate_target_role(cls, v):
        if not v:
            raise ValueError('Must provide a target role')
        return v
