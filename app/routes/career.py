from fastapi import APIRouter, HTTPException
from app.schemas.user import CareerRecommendationRequest
from app.model.career_match import CareerMatchModel

router = APIRouter()
model = CareerMatchModel()

@router.post("/recommend")
def recommend_career(request: CareerRecommendationRequest):
    if not request.skills or not request.interests:
        raise HTTPException(status_code=400, detail="Skills and interests are required")
    return model.recommend(request)