"""
Job Search Tool for ColdReach AI  
Queries job board APIs (JSearch, RemoteOK) or fallback to mock data
"""
from portia import Tool
from pydantic import BaseModel
from typing import List, Optional
import requests
import os

class JobSearchInput(BaseModel):
    roles: List[str]
    locations: List[str]
    max_results: int = 20

class JobPosting(BaseModel):
    id: str
    title: str
    company: str
    location: str
    skills_required: List[str]
    description: str
    contact_email: Optional[str]
    source: str
    url: Optional[str]
    salary_min: Optional[int]
    salary_max: Optional[int]

class JobSearchTool(Tool):
    name = "job_search"
    description = "Search for job postings via API or mock data"

    def run(self, input_data: JobSearchInput) -> List[JobPosting]:
        """Search for relevant job postings"""
        try:
            # Try JSearch API first
            api_key = os.getenv('JSEARCH_API_KEY')
            if api_key:
                return self._search_jsearch_api(input_data, api_key)
            else:
                # Fallback to mock data
                return self._get_mock_jobs(input_data)

        except Exception as e:
            # Always fallback to mock data on error
            return self._get_mock_jobs(input_data)

    def _search_jsearch_api(self, input_data: JobSearchInput, api_key: str) -> List[JobPosting]:
        """Query JSearch API"""
        query = " OR ".join(input_data.roles)
        location = ", ".join(input_data.locations) if input_data.locations else ""

        url = "https://api.openwebninja.com/v1/job-search"
        headers = {"Authorization": f"Bearer {api_key}"}
        params = {
            "query": query,
            "location": location,
            "num_pages": 1
        }

        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        jobs = []
        for job in data.get("jobs", [])[:input_data.max_results]:
            jobs.append(JobPosting(
                id=job.get("job_id", ""),
                title=job.get("job_title", ""),
                company=job.get("employer_name", ""),
                location=job.get("job_city", "") + ", " + job.get("job_state", ""),
                skills_required=job.get("job_required_skills", []) or [],
                description=job.get("job_description", ""),
                contact_email=None,  # Not provided by API
                source="jsearch",
                url=job.get("job_apply_link", ""),
                salary_min=job.get("job_min_salary"),
                salary_max=job.get("job_max_salary")
            ))
        return jobs

    def _get_mock_jobs(self, input_data: JobSearchInput) -> List[JobPosting]:
        """Return mock job data for testing"""
        return [
            JobPosting(
                id="1",
                title="Senior Frontend Developer",
                company="TechCorp",
                location="San Francisco, CA", 
                skills_required=["React", "JavaScript", "TypeScript"],
                description="We're looking for a senior frontend developer...",
                contact_email="hiring@techcorp.com",
                source="mock",
                url="https://techcorp.com/jobs/1",
                salary_min=120000,
                salary_max=160000
            ),
            JobPosting(
                id="2", 
                title="Full Stack Developer",
                company="StartupXYZ",
                location="Remote",
                skills_required=["Python", "React", "PostgreSQL"],
                description="Join our fast-growing startup...",
                contact_email="careers@startupxyz.com", 
                source="mock",
                url="https://startupxyz.com/careers",
                salary_min=100000,
                salary_max=140000
            )
        ]
