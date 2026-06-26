import json

import re
from app.core.llm_client import call_gemini
 
class SkillGapAnalyzerModel:
    """
    Analyzes skill gaps by comparing the user's current skills with the required skills for a given role.
    """
 
    # ROLE_SKILLS = {
    #     "ML Engineer": ["Python", "Machine Learning", "Statistics", "MLOps"],
    #     "Data Scientist": ["Python", "SQL", "Statistics", "Machine Learning"],
    #     "Software Engineer": ["Java", "C++", "Data Structures", "Algorithms"],
    #     # Add more roles as needed
    # }
 
    def analyze(self, request):
        """
        Analyzes the skill gap for a given target role.
 
        Args:
            request (dict): A dictionary containing 'target_role' and 'skills' keys.
 
        Returns:
            dict: A dictionary with the strengths, missing skills, and a readiness score.
        """
        # target_role = request.get("target_role")
        # user_skills = request.get("skills", [])
 
        # if target_role not in self.ROLE_SKILLS:
        #     raise ValueError(f"Unknown role: {target_role}")  # Handle unknown roles
 
        # required_skills = self.ROLE_SKILLS.get(target_role, [])
 
        # # Identify missing and existing skills
        # missing_skills = [skill for skill in required_skills if skill not in user_skills]
        # strengths = [skill for skill in user_skills if skill in required_skills]
 
        # Calculate the readiness score
        # readiness_score = (len(strengths) / len(required_skills)) * 100 if required_skills else 0
 
        # Use the `call_gemini` function to possibly enrich the analysis or provide insights (optional)
        prompt = f"""
        analyze a user's current skills: {', '.join(request.skills)} against a target job role: {request.target_role} and identify skill gaps.

        Follow these rules strictly:
        1. Identify the standard and industry-expected skills for the given target role.
        2. Compare them with the user's available skills.
        3. Identify missing skills clearly.
        4. Calculate an eligibility percentage based on skill match:
        eligibility % = (number of matched skills / total expected skills) * 100
        5. Keep skill names concise and industry-standard.
        6. Return ONLY valid JSON. Do not include explanations or extra text.

        """
        
        enrichment = call_gemini(prompt)
         
        response = re.sub(r'```json\s*|\s*```', '', enrichment).strip()
        data = json.loads(response)
        print(data)
 
        # Return the result
        return data