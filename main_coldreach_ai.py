"""
ColdReach AI - Main Portia Implementation
Multi-agent system for automated job outreach using Portia AI
"""
import os
from dotenv import load_dotenv
from portia import (
    Config,
    Portia, 
    InMemoryToolRegistry,
    PlanBuilder,
    PlanRunState,
    StorageClass,
    Clarification,
    InputClarification,
    MultipleChoiceClarification,
    ClarificationHandler
)
from portia.cli import CLIExecutionHooks
from typing import Callable, Dict, Any, List

# Import custom tools
from resume_parser_tool import ResumeParserTool
from skill_extractor_tool import SkillExtractorTool  
from job_search_tool import JobSearchTool
from job_match_tool import JobMatchTool
from email_template_tool import EmailTemplateTool
from mailer_tool import MailerTool
from outreach_log_tool import OutreachLogTool

# Load environment variables
load_dotenv()

class ColdReachClarificationHandler(ClarificationHandler):
    """Custom clarification handler for ColdReach AI"""

    def handle_input_clarification(
        self,
        clarification: InputClarification,
        on_resolution: Callable[[Clarification, object], None],
        on_error: Callable[[Clarification, object], None],
    ) -> None:
        """Handle user input clarifications"""
        print(f"\n📝 {clarification.user_guidance}")
        user_input = input("Your response: ")
        on_resolution(clarification, user_input)

    def handle_multiple_choice_clarification(
        self,
        clarification: MultipleChoiceClarification, 
        on_resolution: Callable[[Clarification, object], None],
        on_error: Callable[[Clarification, object], None],
    ) -> None:
        """Handle multiple choice clarifications for email approval"""
        print(f"\n🤖 {clarification.user_guidance}")

        if hasattr(clarification, 'context') and 'email_drafts' in clarification.context:
            drafts = clarification.context['email_drafts']
            print("\n📧 Generated Email Drafts:")
            print("=" * 50)

            for i, draft in enumerate(drafts):
                print(f"\nDraft {i+1}:")
                print(f"To: {draft.get('to', 'N/A')}")
                print(f"Subject: {draft.get('subject', 'N/A')}")
                print(f"Tone: {draft.get('tone', 'professional')}")
                print(f"Fit Score: {draft.get('fit_score', 0.0):.1%}")
                print("\nBody:")
                print(draft.get('body_markdown', 'No content'))
                print("-" * 30)

            print("\nOptions:")
            print("1. Approve all drafts")
            print("2. Select specific drafts")
            print("3. Request tone changes") 
            print("4. Edit drafts manually")
            print("5. Cancel outreach")

            choice = input("\nYour choice (1-5): ").strip()

            # Process user choice
            if choice == "1":
                on_resolution(clarification, drafts)
            elif choice == "2":
                selected = self._select_specific_drafts(drafts)
                on_resolution(clarification, selected)
            elif choice == "3":
                modified = self._request_tone_changes(drafts)
                on_resolution(clarification, modified)
            elif choice == "4":
                edited = self._edit_drafts_manually(drafts)
                on_resolution(clarification, edited)
            else:
                on_resolution(clarification, [])  # Cancel
        else:
            # Standard multiple choice
            for i, option in enumerate(clarification.options or []):
                print(f"{i+1}. {option}")

            try:
                choice = int(input("Select option number: ")) - 1
                if 0 <= choice < len(clarification.options):
                    on_resolution(clarification, clarification.options[choice])
                else:
                    on_error(clarification, "Invalid selection")
            except ValueError:
                on_error(clarification, "Invalid input")

    def _select_specific_drafts(self, drafts: List[Dict]) -> List[Dict]:
        """Allow user to select specific drafts to send"""
        print("\nSelect drafts to send (comma-separated numbers, e.g., 1,3):")
        selection = input("Draft numbers: ").strip()

        try:
            indices = [int(x.strip()) - 1 for x in selection.split(",")]
            selected = [drafts[i] for i in indices if 0 <= i < len(drafts)]
            print(f"Selected {len(selected)} drafts for sending.")
            return selected
        except:
            print("Invalid selection, sending all drafts.")
            return drafts

    def _request_tone_changes(self, drafts: List[Dict]) -> List[Dict]:
        """Allow user to request tone changes"""
        print("\nAvailable tones: professional, friendly, persuasive")
        new_tone = input("Select new tone: ").strip().lower()

        if new_tone in ["professional", "friendly", "persuasive"]:
            print(f"\n⚠️ Tone change to '{new_tone}' requested.")
            print("In a full implementation, this would regenerate drafts with new tone.")
            # For demo, just update tone field
            for draft in drafts:
                draft['tone'] = new_tone

        return drafts

    def _edit_drafts_manually(self, drafts: List[Dict]) -> List[Dict]:
        """Allow manual editing of drafts"""
        print("\nManual editing mode:")

        for i, draft in enumerate(drafts):
            print(f"\nEditing Draft {i+1}")
            print("Press Enter to keep current content, or type new content:")

            print(f"Current subject: {draft.get('subject', '')}")
            new_subject = input("New subject (or Enter): ").strip()
            if new_subject:
                draft['subject'] = new_subject

            print("\nCurrent body:")
            print(draft.get('body_markdown', ''))
            print("\n[Type new body content, or press Enter to keep current]")
            new_body = input().strip()
            if new_body:
                draft['body_markdown'] = new_body

        return drafts

def create_coldreach_ai():
    """Create and configure ColdReach AI system"""

    # Configuration
    config = Config.from_default(
        storage_class=StorageClass.CLOUD,  # or StorageClass.MEMORY for local
        llm_provider="anthropic",  # or "openai" 
        default_log_level="INFO"
    )

    # Create tool registry
    tool_registry = InMemoryToolRegistry.from_local_tools(
        ResumeParserTool(),
        SkillExtractorTool(),
        JobSearchTool(), 
        JobMatchTool(),
        EmailTemplateTool(),
        MailerTool(),
        OutreachLogTool()
    )

    # Create execution hooks with custom clarification handler
    execution_hooks = CLIExecutionHooks(
        clarification_handler=ColdReachClarificationHandler()
    )

    # Create Portia instance
    portia = Portia(
        config=config,
        tools=tool_registry,
        execution_hooks=execution_hooks
    )

    return portia

def run_coldreach_workflow(portia: Portia, resume_file_path: str, user_preferences: Dict[str, Any] = None):
    """Run the complete ColdReach AI workflow"""

    preferences = user_preferences or {}
    tone = preferences.get('tone', 'professional')
    max_jobs = preferences.get('max_jobs', 5)

    # Define the user query
    query = f"""
    Analyze my resume and help me with job outreach:
    1. Parse my resume from: {resume_file_path}
    2. Extract my skills and profile information
    3. Find {max_jobs} relevant job opportunities
    4. Match jobs to my skills and experience
    5. Generate personalized cold emails with {tone} tone
    6. Get my approval before sending any emails
    7. Send approved emails and log the results

    Make sure to pause for my approval before sending any emails.
    """

    print("🚀 Starting ColdReach AI workflow...")
    print(f"📄 Resume file: {resume_file_path}")
    print(f"🎯 Preferences: {preferences}")

    try:
        # Run the complete workflow
        plan_run = portia.run(query)

        print("\n✅ Workflow completed!")
        print(f"📊 Final status: {plan_run.state}")

        if plan_run.outputs:
            print("\n📈 Results summary:")
            for key, value in plan_run.outputs.items():
                print(f"  {key}: {value}")

        return plan_run

    except Exception as e:
        print(f"❌ Workflow failed: {str(e)}")
        raise

def main():
    """Main entry point for ColdReach AI"""

    # Check required environment variables
    required_env_vars = ['PORTIA_API_KEY']
    missing_vars = [var for var in required_env_vars if not os.getenv(var)]

    if missing_vars:
        print(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("Please set these in your .env file")
        return

    # Create ColdReach AI system
    coldreach_ai = create_coldreach_ai()

    # Get user inputs
    resume_path = input("📄 Enter path to your resume file: ").strip()

    if not os.path.exists(resume_path):
        print("❌ Resume file not found!")
        return

    print("\n🎛️ Preferences:")
    tone = input("Tone (professional/friendly/persuasive) [professional]: ").strip() or "professional"
    max_jobs = input("Maximum jobs to find [5]: ").strip()
    max_jobs = int(max_jobs) if max_jobs.isdigit() else 5

    preferences = {
        'tone': tone,
        'max_jobs': max_jobs
    }

    # Run workflow
    try:
        plan_run = run_coldreach_workflow(coldreach_ai, resume_path, preferences)
        print("\n🎉 ColdReach AI completed successfully!")

    except KeyboardInterrupt:
        print("\n⏹️ Workflow interrupted by user")
    except Exception as e:
        print(f"\n💥 Unexpected error: {str(e)}")

if __name__ == "__main__":
    main()
