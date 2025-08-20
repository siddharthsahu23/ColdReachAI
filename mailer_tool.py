"""
Mailer Tool for ColdReach AI
Sends emails via Gmail API with OAuth2 authentication
"""
from portia import Tool
from pydantic import BaseModel
from typing import Optional, Dict, Any
import base64
import json
from email.message import EmailMessage

class MailerInput(BaseModel):
    to: str
    subject: str
    body_markdown: str
    cc: Optional[str] = None
    attachments: list = []

class MailerOutput(BaseModel):
    status: str
    message_id: Optional[str] = None
    error: Optional[str] = None
    timestamp: str
    recipient: str

class MailerTool(Tool):
    name = "mailer"
    description = "Send emails via Gmail API or simulation"

    def run(self, input_data: MailerInput) -> MailerOutput:
        """Send email via Gmail API or simulate"""
        try:
            # Check if in simulation mode
            if self._is_simulation_mode():
                return self._simulate_send(input_data)
            else:
                return self._send_via_gmail(input_data)

        except Exception as e:
            return MailerOutput(
                status="failed",
                error=str(e),
                timestamp=self._get_timestamp(),
                recipient=input_data.to
            )

    def _is_simulation_mode(self) -> bool:
        """Check if running in demo/simulation mode"""
        import os
        return os.getenv('DEMO_MODE', 'true').lower() == 'true'

    def _simulate_send(self, input_data: MailerInput) -> MailerOutput:
        """Simulate email sending for demo"""
        return MailerOutput(
            status="sent_simulated",
            message_id=f"sim_{hash(input_data.to + input_data.subject)}",
            timestamp=self._get_timestamp(),
            recipient=input_data.to
        )

    def _send_via_gmail(self, input_data: MailerInput) -> MailerOutput:
        """Send email via Gmail API (requires OAuth setup)"""
        try:
            # Build Gmail service (requires authentication)
            service = self._build_gmail_service()

            # Create email message
            message = EmailMessage()
            message.set_content(input_data.body_markdown)
            message["To"] = input_data.to
            message["Subject"] = input_data.subject

            if input_data.cc:
                message["Cc"] = input_data.cc

            # Encode message
            encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

            # Send via Gmail API
            create_message = {"raw": encoded_message}
            sent_message = (
                service.users()
                .messages()
                .send(userId="me", body=create_message)
                .execute()
            )

            return MailerOutput(
                status="sent",
                message_id=sent_message["id"],
                timestamp=self._get_timestamp(),
                recipient=input_data.to
            )

        except Exception as e:
            raise Exception(f"Gmail API error: {str(e)}")

    def _build_gmail_service(self):
        """Build authenticated Gmail service"""
        # This would require proper OAuth2 setup
        # Return mock service for demo
        pass

    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
