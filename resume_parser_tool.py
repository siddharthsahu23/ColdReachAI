"""
Resume Parser Tool for ColdReach AI
Extracts text from PDF/DOC files using pdfplumber or PyPDF2
"""
import pdfplumber
from portia import Tool
from pydantic import BaseModel
from typing import Optional

class ResumeParserInput(BaseModel):
    file_path: str

class ResumeParserOutput(BaseModel):
    resume_text: str
    pages: int
    file_format: str

class ResumeParserTool(Tool):
    name = "resume_parser"
    description = "Extract plain text from resume PDF/DOC files"

    def run(self, input_data: ResumeParserInput) -> ResumeParserOutput:
        """Extract text from resume file"""
        try:
            if input_data.file_path.endswith('.pdf'):
                with pdfplumber.open(input_data.file_path) as pdf:
                    text = ""
                    for page in pdf.pages:
                        text += page.extract_text() or ""

                return ResumeParserOutput(
                    resume_text=text.strip(),
                    pages=len(pdf.pages),
                    file_format="pdf"
                )
            else:
                raise ValueError(f"Unsupported file format: {input_data.file_path}")

        except Exception as e:
            raise RuntimeError(f"Failed to parse resume: {str(e)}")
