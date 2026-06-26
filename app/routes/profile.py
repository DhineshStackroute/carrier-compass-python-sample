from fastapi import APIRouter, HTTPException
from app.schemas.user import UserProfile
from app.model.user_profile import UserProfilerModel

router = APIRouter(tags=["Profile"])
profiler = UserProfilerModel()

@router.post("/")
def create_profile(profile: UserProfile):
    """
    Create and analyze user profile
    """
    if not profile.skills:
        raise HTTPException(status_code=400, detail="skills are required")
    return profiler.build_summary(profile)

# modify/create profile function to generate profile base on LLM
