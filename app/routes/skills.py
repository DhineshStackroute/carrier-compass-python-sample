from fastapi import APIRouter, HTTPException
from app.schemas.user import SkillGapRequest
from app.model.skill_gap import SkillGapAnalyzerModel

router = APIRouter(tags=["Skills"])
skill_analyzer = SkillGapAnalyzerModel()

@router.post("/analyze")
def analyze_skills(request: SkillGapRequest):
    """
    Analyze skill gaps based on career goal
    """
    try:
        return skill_analyzer.analyze(request)
    except Exception as e:
        if "Unknown role" in str(e):
            raise HTTPException(status_code=404, detail="Role not found")
        raise