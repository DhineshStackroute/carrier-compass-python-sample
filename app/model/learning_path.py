# app/model/learning_path.py
from app.core.llm_client import call_ollama
 
class LearningPathGeneratorModel:
    """
    Generates a structured learning roadmap based on missing skills.
    """
 
    def generate(self, missing_skills):
        """
        Generates a learning roadmap for the missing skills.
 
        Args:
            missing_skills (list): A list of missing skills to generate a learning path for.
 
        Returns:
            dict: A structured roadmap with learning steps and resources.
        """
        if not missing_skills:
            return {"message": "No learning required. You already meet the role requirements."}
 
        # Create a prompt for the Ollama API to generate the roadmap
        prompt = f"""
        You are an expert career mentor.
 
        Missing Skills: {', '.join(missing_skills)}
 
        Create a structured learning roadmap that:
        1. Orders skills from beginner to advanced
        2. Breaks learning into clear steps
        3. Suggests learning resources like official website , some videos based on youtube , pdf file etc...
 
        Return the response strictly in the following JSON format:
 
        {{
          "learning_roadmap": [
            {{
              "step": 1,
              "skill": "",
              "learning_focus": "",
              "suggested_resources": []
            }}
          ]
        }}
 
        Do NOT include explanations or markdown.
        """
 
        try:
            # Call the Ollama API to generate the learning path
            llm_response = call_ollama(prompt)
 
            # Process the response (assuming it's a valid JSON string)
            # Strip any unwanted markdown if present
            llm_response = llm_response.strip()
 
            # Return the roadmap in a structured format
            return {
                "total_missing_skills": len(missing_skills),
                "learning_roadmap": llm_response
            }
 
        except Exception as e:
            # In case of failure, return a fallback roadmap with dummy data
            return {
                "total_missing_skills": len(missing_skills),
                "learning_roadmap": [
                    {
                        "step": index + 1,
                        "skill": skill,
                        "learning_focus": f"Learn fundamentals of {skill}",
                        "suggested_resources": ["YouTube", "Coursera", "Official Docs"]
                    }
                    for index, skill in enumerate(missing_skills)
                ],
                "warning": f"AI roadmap generation failed: {str(e)}"
            }