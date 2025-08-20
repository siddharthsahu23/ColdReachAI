"""
Outreach Log Tool for ColdReach AI
Logs outreach activities to Google Sheets, Notion, or local CSV
"""
from portia import Tool
from pydantic import BaseModel
from typing import List, Dict, Any
import csv
import json
from datetime import datetime

class OutreachLogInput(BaseModel):
    user_profile: dict
    matches: List[dict]
    approved_email_drafts: List[dict] 
    send_statuses: List[dict]

class OutreachLogOutput(BaseModel):
    status: str
    records_logged: int
    log_location: str
    timestamp: str

class OutreachLogTool(Tool):
    name = "outreach_log"
    description = "Log outreach activities for analytics and tracking"

    def run(self, input_data: OutreachLogInput) -> OutreachLogOutput:
        """Log outreach data to configured destination"""
        try:
            # Prepare log records
            records = self._prepare_log_records(input_data)

            # Log to CSV (could be extended to Sheets/Notion)
            log_file = self._log_to_csv(records)

            return OutreachLogOutput(
                status="logged",
                records_logged=len(records),
                log_location=log_file,
                timestamp=datetime.now().isoformat()
            )

        except Exception as e:
            return OutreachLogOutput(
                status="failed",
                records_logged=0, 
                log_location="",
                timestamp=datetime.now().isoformat()
            )

    def _prepare_log_records(self, input_data: OutreachLogInput) -> List[Dict[str, Any]]:
        """Prepare structured log records"""
        records = []

        for i, draft in enumerate(input_data.approved_email_drafts):
            # Find corresponding match and send status
            job_id = draft.get('job_id', '')
            match = next((m for m in input_data.matches if m.get('job', {}).get('id') == job_id), None)
            send_status = input_data.send_statuses[i] if i < len(input_data.send_statuses) else {}

            record = {
                'timestamp': datetime.now().isoformat(),
                'user_name': input_data.user_profile.get('name', ''),
                'user_email': input_data.user_profile.get('email', ''),
                'job_id': job_id,
                'job_title': match.get('job', {}).get('title', '') if match else '',
                'company': match.get('job', {}).get('company', '') if match else '',
                'fit_score': match.get('fit_score', 0.0) if match else 0.0,
                'matched_skills': ', '.join(match.get('matched_skills', [])) if match else '',
                'email_subject': draft.get('subject', ''),
                'email_to': draft.get('to', ''),
                'send_status': send_status.get('status', 'unknown'),
                'message_id': send_status.get('message_id', ''),
                'tone': draft.get('tone', 'professional')
            }
            records.append(record)

        return records

    def _log_to_csv(self, records: List[Dict[str, Any]]) -> str:
        """Log records to CSV file"""
        filename = f"outreach_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

        if records:
            fieldnames = records[0].keys()

            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(records)

        return filename
