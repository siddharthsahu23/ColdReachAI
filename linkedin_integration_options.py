
# ColdReach AI - LinkedIn Integration Options

## Option 1: LinkedIn Message Generator (Recommended)
# Generate LinkedIn messages for manual sending - safest approach

class LinkedInMessageTool(Tool):
    name = "linkedin_message_generator"
    description = "Generate LinkedIn messages for manual sending"

    def run(self, input_data):
        """Generate LinkedIn-optimized messages"""
        linkedin_prompt = f"""
        Create a LinkedIn message for professional outreach:

        Constraints for LinkedIn:
        - Maximum 300 characters (LinkedIn's limit)
        - Professional but personable tone
        - Reference their LinkedIn profile/company
        - Clear call-to-action
        - No attachments mentioned (LinkedIn limitation)

        Context:
        Role: {input_data.job_title}
        Company: {input_data.company}
        Skills Match: {input_data.matched_skills}

        Generate both connection request message and follow-up message.
        """

        return {
            "connection_request": "Hi [Name], I saw your work at [Company] and would love to connect! I'm interested in [Role] opportunities and have experience with [Skills].",
            "follow_up_message": "Thanks for connecting! I noticed you're hiring for [Role] - my background in [Skills] aligns well. Would you be open to a brief conversation?",
            "platform": "linkedin",
            "manual_send_required": True,
            "character_count": 280
        }

## Option 2: Third-Party API Integration (Higher Risk)
# Using services like Unipile for LinkedIn automation

class UnipileLinkedInTool(Tool):
    name = "unipile_linkedin"
    description = "Send LinkedIn messages via Unipile API"

    def run(self, input_data):
        """Send LinkedIn message via third-party API"""
        # WARNING: This bypasses LinkedIn's official API
        # Higher risk of account restrictions

        unipile_client = UnipileClient(
            api_key=os.getenv('UNIPILE_API_KEY'),
            base_url="https://api.unipile.com"
        )

        try:
            response = unipile_client.messaging.send_linkedin_message({
                "recipient_id": input_data.linkedin_profile_id,
                "message": input_data.message_content,
                "account_id": input_data.sender_linkedin_account
            })

            return {
                "status": "sent",
                "message_id": response.id,
                "platform": "linkedin",
                "risk_level": "high",
                "compliance_warning": "Not using official LinkedIn API"
            }

        except Exception as e:
            return {
                "status": "failed",
                "error": str(e),
                "recommendation": "Switch to manual sending"
            }

## Option 3: LinkedIn Profile Enhancement
# Enhance job matching with LinkedIn profile data

class LinkedInProfileTool(Tool):
    name = "linkedin_profile_analyzer"  
    description = "Analyze LinkedIn profiles for better matching"

    def run(self, input_data):
        """Extract data from LinkedIn profiles"""
        # This would require web scraping (risky) or official API access

        profile_data = {
            "name": "John Doe",
            "current_role": "Senior Developer",
            "company": "TechCorp",
            "experience_years": 5,
            "skills": ["Python", "React", "AWS"],
            "education": "CS Degree",
            "connections": 500,
            "recent_activity": "Posted about AI development",
            "profile_url": "https://linkedin.com/in/johndoe"
        }

        return {
            "profile_data": profile_data,
            "match_score": 0.85,
            "personalization_hooks": [
                "Recent post about AI development",
                "Shared connection: Sarah Smith", 
                "Alumni of same university"
            ],
            "outreach_recommendation": "Reference their AI post and mention shared connection"
        }

## Option 4: Hybrid Approach (RECOMMENDED)
# Combine AI generation with manual execution

class LinkedInHybridTool(Tool):
    name = "linkedin_hybrid_outreach"
    description = "AI-generated content for manual LinkedIn outreach"

    def run(self, input_data):
        """Generate LinkedIn outreach materials for manual execution"""

        # Generate multiple LinkedIn message variants
        variants = []
        for tone in ['professional', 'friendly', 'direct']:
            message = self._generate_linkedin_message(input_data, tone)
            variants.append({
                "tone": tone,
                "connection_request": message['connection'],
                "follow_up": message['follow_up'],
                "character_count": len(message['connection']),
                "recommended_timing": "Send within 24-48 hours"
            })

        return {
            "message_variants": variants,
            "linkedin_profile_url": input_data.target_profile,
            "personalization_notes": [
                "Check their recent posts before sending",
                "Look for mutual connections",
                "Review their company's recent news"
            ],
            "safety_guidelines": {
                "daily_limit": "Max 10-20 connection requests",
                "spacing": "Wait 2-4 hours between sends",
                "follow_up_timing": "Wait 3-7 days after connection"
            },
            "manual_execution_required": True
        }

