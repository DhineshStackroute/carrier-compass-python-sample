from app.core.llm_client import call_gemini
import json

import re


class PortfolioAdvisorModel:
    def suggest(self, profile):
        prompt = f"""
        Based on the following **user profile**, analyze the candidate’s background, skills, experience level, and career goals.

            Your task:
            1. Suggest **2–3 impactful, resume-ready project ideas** that:
            - Align with the user’s target role
            - Showcase in-demand skills
            - Are realistic and industry-relevant
            - Can be highlighted in a portfolio or GitHub

            2. Provide **2–3 personalized tips** to improve the user’s portfolio for job applications
            (e.g., project presentation, tech stack choices, documentation, metrics, deployment, storytelling).

            ### User Profile:
            {{USER_PROFILE}}

            ### Output Requirements:
            - Return the response **only in valid JSON**
            - Do NOT include explanations outside JSON
            - Use the following structure:

            {
            "projects": [
                {
                "title": "Project Title",
                "description": "Brief description of what the project does and why it is valuable",
                "skills_demonstrated": ["Skill 1", "Skill 2", "Skill 3"]
                }
            ],
            "tips": [
                "Personalized portfolio improvement tip 1",
                "Personalized portfolio improvement tip 2",
                "Personalized portfolio improvement tip 3"
            ]
            }

        {profile}
        """
        response = call_gemini(prompt)

        data = re.sub(r'```json\s*|\s*```', '', response).strip()
        result = json.loads(data)
       
        # Fallback: return raw text if not JSON
        return result
