from fastapi import APIRouter
from app.schemas.interview import InterviewQuestionRequest, InterviewAnswerRequest
from app.model.interview import InterviewCoachModel

router = APIRouter(tags=["Interview"])
interview_model = InterviewCoachModel()

@router.post("/questions")
def ask_interview_question(request: InterviewQuestionRequest):
    """
    Generate an interview question for a given role
    """
    return interview_model.ask_question(request)


@router.post("/evaluate")
def evaluate_interview_answer(request: InterviewAnswerRequest):
    """
    Evaluate interview answer and provide feedback
    """
    result = interview_model.evaluate_answer(request)
    return result