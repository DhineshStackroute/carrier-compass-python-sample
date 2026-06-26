from fastapi import FastAPI
from app.routes.career import router as career_router
from app.routes.profile import router as profile_router
from app.routes.skills import router as skills_router
from app.routes.learning import router as learning_router
from app.routes.portfolio import router as portfolio_router
from app.routes.interview import router as interview_router

app = FastAPI(title="Career Compass – AI Career Growth Partner")

app.include_router(profile_router, prefix="/profile")
app.include_router(career_router, prefix="/career")
app.include_router(skills_router, prefix="/skills")
app.include_router(learning_router, prefix="/learning")
app.include_router(portfolio_router, prefix="/portfolio")
app.include_router(interview_router, prefix="/interview")