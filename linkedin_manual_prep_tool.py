
class LinkedInManualPrepTool(Tool):
    name = "linkedin_manual_prep"
    description = "Prepare LinkedIn messages for safe manual execution"

    def run(self, input_data):
        """Prepare step-by-step LinkedIn outreach instructions"""
        linkedin_messages = input_data.get('linkedin_messages', [])

        instructions = []
        for i, msg_data in enumerate(linkedin_messages):
            job = msg_data.get('job', {})
            variants = msg_data.get('message_variants', [])

            instruction = {
                "step": i + 1,
                "company": job.get('company', 'Company'),
                "role": job.get('title', 'Role'),
                "target_profile": job.get('linkedin_profile_url', 'Find hiring manager on LinkedIn'),
                "connection_message": variants[0].get('connection_request', '') if variants else '',
                "follow_up_message": variants[0].get('follow_up', '') if variants else '',
                "timing_guidance": {
                    "connection_request": "Send immediately",
                    "follow_up": "Wait 3-7 days after connection acceptance", 
                    "spacing": "Wait 2-4 hours between different company outreach"
                },
                "safety_reminders": [
                    "Check daily limit before sending (10-20 max)",
                    "Personalize message with their recent activity",
                    "Don't send if you've reached weekly limit"
                ]
            }
            instructions.append(instruction)

        # Generate summary CSV for easy tracking
        summary_csv = self._generate_tracking_csv(instructions)

        return {
            "manual_instructions": instructions,
            "tracking_file": summary_csv,
            "safety_guidelines": {
                "daily_limits": "10-20 connection requests max",
                "weekly_limits": "100 invites for free accounts, 200 for premium",
                "spacing": "2-4 hours between sends",
                "follow_up_timing": "3-7 days after acceptance"
            },
            "execution_status": "ready_for_manual",
            "total_outreach_count": len(instructions)
        }

    def _generate_tracking_csv(self, instructions):
        """Generate CSV file for tracking LinkedIn outreach"""
        import csv
        from datetime import datetime

        filename = f"linkedin_outreach_tracker_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

        with open(filename, 'w', newline='') as csvfile:
            fieldnames = [
                'step', 'company', 'role', 'connection_sent', 
                'connection_accepted', 'follow_up_sent', 'response_received', 'notes'
            ]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

            for instruction in instructions:
                writer.writerow({
                    'step': instruction['step'],
                    'company': instruction['company'],
                    'role': instruction['role'],
                    'connection_sent': '',
                    'connection_accepted': '',
                    'follow_up_sent': '',
                    'response_received': '',
                    'notes': ''
                })

        return filename
