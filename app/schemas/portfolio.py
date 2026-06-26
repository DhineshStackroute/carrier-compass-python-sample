from pydantic import BaseModel, Field, field_validator
from typing import List

class PortfolioRequest(BaseModel):
    profile: dict = Field(..., description="User profile information")

    @field_validator('profile')
    def validate_profile(cls, v):
        if not isinstance(v, dict):
            raise ValueError('Profile must be a dictionary')
        if 'education' not in v or 'experience' not in v or 'skills' not in v:
            raise ValueError('Profile must contain education, experience, and skills')
        return v

class PortfolioResponse(BaseModel):
    projects: List[str] = Field(..., min_items=2, max_items=3, description="List of 2-3 project ideas")
    tips: List[str] = Field(..., min_items=2, max_items=3, description="List of 2-3 portfolio improvement tips")

    @field_validator('projects')
    def validate_projects(cls, v):
        if not all(project.strip() for project in v):
            raise ValueError('All projects must be non-empty strings')
        return v

    @field_validator('tips')
    def validate_tips(cls, v):
        if not all(tip.strip() for tip in v):
            raise ValueError('All tips must be non-empty strings')
        return v
