from fastapi import APIRouter
from app.schemas.learning import LearningPathRequest
from app.model.learning_path import LearningPathGeneratorModel

router = APIRouter(tags=["Learning"])
learning_model = LearningPathGeneratorModel()

@router.post("/path")
def generate_roadmap(request: LearningPathRequest):
    """
    Generate learning roadmap from missing skills
    """
    return learning_model.generate(request.skill_gaps)
