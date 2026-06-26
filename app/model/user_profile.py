from app.core.llm_client import call_gemini

class UserProfilerModel:
    def build_summary(self, profile):
        # Create a prompt for the LLM to generate a structured profile summary
        prompt = f"""
        Based on the following user profile information, generate a structured profile summary:

        Education: {profile.education}
        Years of Experience: {profile.experience}
        Skills: {', '.join(profile.skills) if profile.skills else 'None'}
        Interests: {', '.join(profile.interests)}
        Career Goal: {profile.goal}

        Please provide a structured summary that includes:
        1. Professional background overview
        2. Key skills and competencies
        3. Career aspirations and interests
        4. Experience level assessment
        5. Potential career paths or recommendations

        Keep the summary concise but informative, around 200-300 words.
        """

        try:
            llm_summary = call_gemini(prompt)
        except Exception as e:
            # Fallback if LLM fails
            llm_summary = f"Profile summary generation failed: {str(e)}"

        # Determine experience level
        if profile.experience < 2:
            experience_level = "Entry-level"
        elif profile.experience < 5:
            experience_level = "Mid-level"
        else:
            experience_level = "Senior-level"

        return {
            "status": "profile_created",
            "experience_level": experience_level,
            "education": profile.education,
            "years_experience": profile.experience,
            "skills": profile.skills,
            "interests": profile.interests,
            "career_goal": profile.goal,
            "structured_summary": llm_summary
        }