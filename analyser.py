from google import genai
from dotenv import load_dotenv
import os
import json

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_resume(resume_text, job_role="Software Engineer"):

    prompt = f"""
You are a senior hiring manager at a top tech company.
Analyze the resume below for the role of {job_role}.

Return ONLY a valid JSON object. No extra text. No explanation.
Exactly this structure:

{{
  "overall_score": <number 1 to 10>,
  "ats_score": <number 1 to 100>,
  "strengths": ["strength 1", "strength 2", "strength 3"],
  "weaknesses": ["weakness 1", "weakness 2", "weakness 3"],
  "missing_skills": ["skill 1", "skill 2", "skill 3", "skill 4"],
  "quick_wins": ["tip 1", "tip 2", "tip 3"],
  "verdict": "2 sentence honest verdict here."
}}

RESUME:
{resume_text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    # Clean and convert to Python dictionary
    raw = response.text.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()

    return json.loads(raw)