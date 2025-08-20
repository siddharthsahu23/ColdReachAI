"""
Skill Extractor Tool for ColdReach AI
Uses LLM prompt to extract structured profile from resume text
"""
from portia import Tool
from pydantic import BaseModel
from typing import List, Optional
import json

class SkillExtractorInput(BaseModel):
    resume_text: str

class UserProfile(BaseModel):
    name: str
    email: str
    skills: List[str]
    experience_summary: str
    seniority: str  # junior/mid/senior/lead
    target_roles: List[str]
    preferred_locations: List[str]
    tone: str = "professional"

class SkillExtractorTool(Tool):
    name = "skill_extractor"
    description = "Extract structured profile from resume text using LLM"

    def run(self, input_data: SkillExtractorInput) -> UserProfile:
        """Use LLM to extract structured profile"""
        prompt = f"""
        Extract a structured profile from the resume text. Return JSON:
        {{
            "name": "string",
            "email": "string", 
            "skills": ["skill1", "skill2"],
            "experience_summary": "brief summary",
            "seniority": "junior/mid/senior/lead",
            "target_roles": ["role1", "role2"],
            "preferred_locations": ["location1", "location2"]
        }}

        Guidelines:
        - Normalize skills to canonical forms (e.g., Py -> Python)
        - If role preferences not explicit, infer from skills and experience
        - Categorize seniority based on years of experience and role titles

        Resume: {input_data.resume_text}
        """

        # In production, use configured LLM client
        # For now, return mock data
        return UserProfile(
            name="John Doe",
            email="john.doe@email.com",
            skills=["Python", "JavaScript", "React", "Node.js", "SQL"],
            experience_summary="Frontend developer with 3 years experience in React and modern web technologies",
            seniority="mid",
            target_roles=["Frontend Developer", "Full Stack Developer", "React Developer"],
            preferred_locations=["Remote", "San Francisco", "New York"],
            tone="professional"
        )
