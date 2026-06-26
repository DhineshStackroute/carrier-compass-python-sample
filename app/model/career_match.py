# from app.core.llm_client import call_ollama
from app.core.llm_client import call_gemini
import json
import re  # For stripping markdown if needed

class CareerMatchModel:

    def recommend(self, request):
        
        prompt = f"""
        Based on the user's skills: {', '.join(request.skills) if request.skills else 'None'} 
        and interests: {', '.join(request.interests) if request.interests else 'None'}, 
        I want you to recommend 3 suitable job roles.

        For each role, provide:
        - role: The job title
        - fit_score: A score from 0-100 indicating how well it fits
        - fit_reason: A brief reason for the fit

        Return the response as a valid JSON object with a key "recommended_roles" containing a list of these role objects. Do not include any extra text.
        """

        try:
            llm_response = call_gemini(prompt)
            # Strip potential markdown code blocks (e.g., ```json ... ```)
            llm_response = re.sub(r'```json\s*|\s*```', '', llm_response).strip()
                        
            # llm_response = call_gemini(prompt)
            # Parse the JSON response
            data = json.loads(llm_response)
            return data
        except (json.JSONDecodeError, Exception) as e:
            # Fallback to dummy data if parsing fails
            return {
                "recommended_roles": [
                    {"role": "Data Scientist", "fit_score": 85, "fit_reason": "Good match"},
                    {"role": "ML Engineer", "fit_score": 80, "fit_reason": "Close match"},
                    {"role": "Data Analyst", "fit_score": 75, "fit_reason": "Decent match"}
                ]
            }
   