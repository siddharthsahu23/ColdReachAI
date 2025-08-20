"""
Mock data for ColdReach AI demo
Contains sample resumes, job postings, and email templates
"""

# Mock job postings  
MOCK_JOB_POSTINGS = [
    {
        "id": "job_001",
        "title": "Senior Frontend Developer", 
        "company": "TechFlow Inc",
        "location": "San Francisco, CA (Remote OK)",
        "skills_required": ["React", "TypeScript", "GraphQL", "Jest"],
        "description": "We're looking for a senior frontend developer to join our growing team.",
        "contact_email": "hiring@techflow.com",
        "source": "mock",
        "salary_min": 140000,
        "salary_max": 180000
    },
    {
        "id": "job_002", 
        "title": "Full Stack Engineer",
        "company": "DataViz Solutions", 
        "location": "Remote",
        "skills_required": ["React", "Python", "PostgreSQL", "AWS"],
        "description": "Join our team building next-generation data visualization tools.",
        "contact_email": "careers@dataviz.io",
        "source": "mock",
        "salary_min": 120000,
        "salary_max": 160000
    }
]

def get_mock_data():
    """Return mock data for demo purposes"""
    return {
        "job_postings": MOCK_JOB_POSTINGS
    }
