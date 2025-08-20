"""
Job Match Tool for ColdReach AI
Simple rule-based matching using skill overlap and cosine/Jaccard similarity
"""
from portia import Tool
from pydantic import BaseModel
from typing import List
import math
from collections import Counter

class JobMatchInput(BaseModel):
    user_skills: List[str]
    job_postings: List[dict]
    top_n: int = 5

class MatchResult(BaseModel):
    job: dict
    fit_score: float
    matched_skills: List[str] 
    gaps: List[str]
    rationale: str

class JobMatchTool(Tool):
    name = "job_match"
    description = "Match user skills to job postings using similarity scoring"

    def run(self, input_data: JobMatchInput) -> List[MatchResult]:
        """Calculate match scores and return top N matches"""
        matches = []

        for job in input_data.job_postings:
            score, matched_skills, gaps = self._calculate_match_score(
                input_data.user_skills, 
                job.get('skills_required', [])
            )

            rationale = self._generate_rationale(score, matched_skills, gaps)

            matches.append(MatchResult(
                job=job,
                fit_score=score,
                matched_skills=matched_skills,
                gaps=gaps,
                rationale=rationale
            ))

        # Sort by fit score and return top N
        matches.sort(key=lambda x: x.fit_score, reverse=True)
        return matches[:input_data.top_n]

    def _calculate_match_score(self, user_skills: List[str], job_skills: List[str]) -> tuple:
        """Calculate Jaccard similarity score"""
        if not job_skills:
            return 0.0, [], user_skills

        # Normalize skills (case insensitive)
        user_skills_norm = set(skill.lower().strip() for skill in user_skills)
        job_skills_norm = set(skill.lower().strip() for skill in job_skills)

        # Find intersection and gaps
        matched = user_skills_norm.intersection(job_skills_norm)
        gaps = list(job_skills_norm - user_skills_norm)

        # Jaccard similarity
        union = user_skills_norm.union(job_skills_norm)
        score = len(matched) / len(union) if union else 0.0

        # Bonus for framework/language matches
        framework_bonus = 0.1 if any(skill in ['react', 'python', 'javascript'] 
                                   for skill in matched) else 0.0

        final_score = min(score + framework_bonus, 1.0)

        return final_score, list(matched), gaps

    def _generate_rationale(self, score: float, matched_skills: List[str], gaps: List[str]) -> str:
        """Generate human-readable match rationale"""
        if score >= 0.8:
            return f"Excellent match! Strong overlap in {len(matched_skills)} key skills: {', '.join(matched_skills[:3])}"
        elif score >= 0.6:
            return f"Good match with {len(matched_skills)} matching skills. May need to learn: {', '.join(gaps[:2])}"
        elif score >= 0.4:
            return f"Moderate match. Has {len(matched_skills)} relevant skills but several gaps: {', '.join(gaps[:3])}"
        else:
            return f"Lower match. Limited skill overlap, would require significant upskilling."
