from pydantic import BaseModel, field_validator
from typing import Dict, List, Optional

class UserProfile(BaseModel):
    education: str
    experience: int  # changed from experience_years
    skills: Optional[List[str]] = None  # made optional
    interests: List[str]
    goal: str  # changed from career_goal
    
    @field_validator('experience')
    def experience_must_be_positive(cls, v):
        if v < 0:
            raise ValueError('Experience must be positive')
        return v
    
    @field_validator('education')
    def education_must_be_non_empty(cls, v):
        if not v:
            raise ValueError('Education must not be empty')
        return v
    
    @field_validator('goal')
    def goal_must_be_non_empty(cls, v):
        if not v:
            raise ValueError('Goal must not be empty')
        return v

class CareerRecommendationRequest(BaseModel):
    skills: List[str]

    @field_validator('skills')
    def skills_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Skills must not be empty')
        return v

    interests: List[str]

    @field_validator('interests')
    def interests_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Interests must not be empty')
        return v

class SkillGapRequest(BaseModel):
    skills: List[str]

    @field_validator('skills')
    def skills_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Skills must not be empty')
        return v

    target_role: str

    @field_validator('target_role')
    def target_role_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Target role must not be empty')
        return v
