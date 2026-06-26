import json
import re  # For stripping markdown if needed
from app.core.llm_client import call_gemini
from app.schemas.interview import InterviewQuestionRequest, InterviewAnswerRequest


class InterviewCoachModel:

    def ask_question(self, request: InterviewQuestionRequest):
        """
        Generate an interview question for a given role
        """
        # Use the role from the request to generate the question
        question_prompt = f"Generate an interview question for a {request.role} and level {request.level}"
        return call_gemini(question_prompt)
    def evaluate_answer(self, request: InterviewAnswerRequest):
        """
        Evaluate interview answer and provide feedback
        """
        # Use the question and answer from the request to evaluate the answer
        evaluation_prompt = f"""
        evaluate a candidate’s interview answer based on the given question and target role.

            Evaluation Criteria:
            1. Relevance to the question
            2. Technical or domain accuracy
            3. Clarity and structure of the answer
            4. Depth of understanding
            5. Communication quality (concise, confident, professional)

            Scoring Rules:
            - Score each criterion from 0 to 10
            - Calculate overall score as the average of all criteria
            - Provide clear, constructive feedback
            - Suggest specific improvements

            STRICT RULES:
            - Return ONLY valid JSON
            - Do NOT include explanations outside JSON
            - Keep feedback concise and actionable

            Question: {request.question}
            Answer: {request.answer}

            Return the response as a valid JSON object with keys "feedback" , "score", "relavance", "accuracy", "clarity", "depth", "communication" .
        
        """
        
        evaluation_result = call_gemini(evaluation_prompt)

        data= json.loads(evaluation_result)
        
        # Parse the evaluation result and extract the score and feedback

        # result = json.loads(evaluation_result)
        result = evaluation_result
        return  result