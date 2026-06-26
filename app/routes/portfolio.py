from fastapi import APIRouter
from app.schemas.user import UserProfile
from app.model.portfolio import PortfolioAdvisorModel

router = APIRouter(tags=["Portfolio"])
portfolio_model = PortfolioAdvisorModel()

@router.post("/suggest")
def suggest_portfolio(profile: UserProfile):
    """
    Suggest portfolio projects and resume tips
    """
    return portfolio_model.suggest(profile)