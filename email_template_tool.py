"""
Email Template Tool for ColdReach AI
Uses LLM to generate personalized cold emails with specific constraints
"""
from portia import Tool
from pydantic import BaseModel
from typing import Optional

class EmailTemplateInput(BaseModel):
    user_profile: dict
    job_posting: dict
    matched_skills: list
    fit_score: float
    tone: str = "professional"

class EmailDraft(BaseModel):
    job_id: str
    subject: str
    body_markdown: str
    to: Optional[str]
    cc: Optional[str] = None
    attachments: list = []
    tone: str
    fit_score: float

class EmailTemplateTool(Tool):
    name = "email_template"
    description = "Generate personalized cold emails using LLM"

    def run(self, input_data: EmailTemplateInput) -> EmailDraft:
        """Generate tailored cold email"""

        # Create LLM prompt
        prompt = self._create_email_prompt(input_data)

        # For demo, return structured email
        # In production, call configured LLM
        subject, body = self._generate_email_content(input_data)

        return EmailDraft(
            job_id=input_data.job_posting.get('id', ''),
            subject=subject,
            body_markdown=body,
            to=input_data.job_posting.get('contact_email', 'hiring@company.com'),
            tone=input_data.tone,
            fit_score=input_data.fit_score
        )

    def _create_email_prompt(self, input_data: EmailTemplateInput) -> str:
        """Create LLM prompt for email generation"""
        return f"""
        Create a concise, high-response cold email for job outreach. Return JSON with subject and body_markdown.

        Constraints:
        - 120-170 words, skimmable, zero fluff
        - First line: tailored hook referencing role/company impact  
        - Body: 2 proof points aligned to job needs using matched skills
        - CTA: ask for short call or referral, mention resume
        - Tone: {input_data.tone}, avoid hype, be professional and specific

        Context:
        User: {input_data.user_profile.get('name', 'Candidate')}
        Role: {input_data.job_posting.get('title', 'Position')}
        Company: {input_data.job_posting.get('company', 'Company')}
        Matched Skills: {', '.join(input_data.matched_skills)}
        Fit Score: {input_data.fit_score:.1%}
        Experience: {input_data.user_profile.get('experience_summary', '')}
        """

    def _generate_email_content(self, input_data: EmailTemplateInput) -> tuple:
        """Generate email subject and body (demo implementation)"""
        company = input_data.job_posting.get('company', 'your company')
        role = input_data.job_posting.get('title', 'the position')
        skills = ', '.join(input_data.matched_skills[:3])
        name = input_data.user_profile.get('name', 'Candidate')

        subject = f"Application for {role} - {skills} expertise"

        if input_data.tone == "friendly":
            body = f"""Hi there!

I came across your {role} opening at {company} and was excited by the opportunity to contribute to your team's success.

With strong experience in {skills}, I believe I could add immediate value to your projects. In my recent work, I've successfully delivered solutions using these exact technologies, particularly focusing on scalable and maintainable code.

My background in {input_data.user_profile.get('experience_summary', 'software development')} has prepared me well for the challenges outlined in your job description.

Would you be open to a brief 15-minute conversation this week? I'd love to share how my skills align with your needs and learn more about your team's goals.

I've attached my resume for your review.

Best regards,
{name}"""

        elif input_data.tone == "persuasive":
            body = f"""Dear Hiring Manager,

Your {role} position at {company} caught my attention because it perfectly aligns with my proven expertise in {skills}.

I've delivered measurable results using these technologies, including [specific achievement example]. My track record in {input_data.user_profile.get('experience_summary', 'development')} demonstrates my ability to drive projects from concept to completion.

What sets me apart is not just technical proficiency, but my focus on solving real business problems through code. I'm confident I can contribute immediately to your team's objectives.

I'd appreciate the opportunity to discuss how my skills can benefit {company}. Are you available for a brief call this week?

Resume attached for your consideration.

Regards,
{name}"""

        else:  # professional
            body = f"""Dear {company} Team,

I am writing to express my interest in the {role} position. Your requirements align closely with my expertise in {skills}.

My professional experience includes {input_data.user_profile.get('experience_summary', 'software development')}, with particular strength in the technologies you've specified. I have successfully delivered projects that required both technical excellence and collaborative problem-solving.

I believe my background positions me well to contribute meaningfully to your team and help advance your technical objectives.

I would welcome the opportunity to discuss how my qualifications align with your needs. Could we schedule a brief conversation this week?

Please find my resume attached.

Sincerely,
{name}"""

        return subject, body
