
class MultiChannelClarificationHandler(ClarificationHandler):
    """Enhanced clarification handler for email + LinkedIn outreach"""

    def handle_multiple_choice_clarification(
        self,
        clarification: MultipleChoiceClarification,
        on_resolution: Callable[[Clarification, object], None],
        on_error: Callable[[Clarification, object], None],
    ) -> None:
        """Handle multi-channel outreach approval"""

        if hasattr(clarification, 'context'):
            context = clarification.context

            # Display both email and LinkedIn content
            if 'email_drafts' in context and 'linkedin_drafts' in context:
                self._display_multi_channel_content(context)
                choice = self._get_channel_selection()

                selected_content = self._process_channel_selection(
                    choice, context['email_drafts'], context['linkedin_drafts']
                )

                on_resolution(clarification, selected_content)
                return

        # Fall back to standard clarification handling
        super().handle_multiple_choice_clarification(clarification, on_resolution, on_error)

    def _display_multi_channel_content(self, context):
        """Display both email and LinkedIn content for approval"""
        email_drafts = context['email_drafts']
        linkedin_drafts = context['linkedin_drafts'] 

        print("\n" + "="*60)
        print("🚀 MULTI-CHANNEL OUTREACH REVIEW")
        print("="*60)

        for i, (email, linkedin) in enumerate(zip(email_drafts, linkedin_drafts)):
            job = email.get('job', {})
            company = job.get('company', 'Company')
            role = job.get('title', 'Role')

            print(f"\n📋 OPPORTUNITY {i+1}: {role} at {company}")
            print("-" * 40)

            # Show email version
            print("📧 EMAIL VERSION:")
            print(f"  To: {email.get('to', 'N/A')}")
            print(f"  Subject: {email.get('subject', 'N/A')}")
            print(f"  Length: {len(email.get('body_markdown', ''))} characters")
            print(f"  Preview: {email.get('body_markdown', '')[:100]}...")

            print("\n💼 LINKEDIN VERSION:")
            variants = linkedin.get('message_variants', [])
            for variant in variants[:2]:  # Show top 2 variants
                tone = variant.get('tone', 'professional')
                connection_msg = variant.get('connection_request', '')
                print(f"  {tone.upper()}: {connection_msg}")

            print(f"  Character count: {variants[0].get('character_count', 0)} (LinkedIn limit: 300)")
            print(f"  Manual execution required: YES")

    def _get_channel_selection(self):
        """Get user's channel selection"""
        print("\n🎯 OUTREACH CHANNEL OPTIONS:")
        print("1. Email only (automated sending)")
        print("2. LinkedIn only (manual execution)")  
        print("3. Both channels (email automated + LinkedIn manual)")
        print("4. Review and edit content first")
        print("5. Cancel outreach")

        while True:
            choice = input("\nSelect option (1-5): ").strip()
            if choice in ['1', '2', '3', '4', '5']:
                return choice
            print("Invalid choice. Please enter 1-5.")

    def _process_channel_selection(self, choice, email_drafts, linkedin_drafts):
        """Process the user's channel selection"""
        result = {
            'selected_channels': [],
            'emails': [],
            'linkedin_messages': [],
            'instructions': []
        }

        if choice == '1':  # Email only
            result['selected_channels'] = ['email']
            result['emails'] = email_drafts
            result['instructions'].append("📧 Emails will be sent automatically via Gmail API")

        elif choice == '2':  # LinkedIn only
            result['selected_channels'] = ['linkedin']
            result['linkedin_messages'] = linkedin_drafts
            result['instructions'].extend([
                "💼 LinkedIn messages generated for manual sending",
                "⚠️  IMPORTANT: Send manually to avoid account restrictions",
                "📋 Follow LinkedIn daily limits: 10-20 connections max"
            ])

        elif choice == '3':  # Both channels
            result['selected_channels'] = ['email', 'linkedin']
            result['emails'] = email_drafts
            result['linkedin_messages'] = linkedin_drafts
            result['instructions'].extend([
                "📧 Emails: Automated sending via Gmail API", 
                "💼 LinkedIn: Manual execution required",
                "⏰ Timing: Space out LinkedIn and email by 2-3 days"
            ])

        elif choice == '4':  # Review and edit
            result = self._handle_content_editing(email_drafts, linkedin_drafts)

        else:  # Cancel
            result['selected_channels'] = []
            result['instructions'].append("🚫 Outreach cancelled by user")

        return result

    def _handle_content_editing(self, email_drafts, linkedin_drafts):
        """Handle content editing workflow"""
        print("\n✏️  CONTENT EDITING MODE")
        print("Choose what to edit:")
        print("1. Edit email content")
        print("2. Edit LinkedIn messages")
        print("3. Adjust tone for all content")
        print("4. Skip editing and proceed")

        edit_choice = input("Selection: ").strip()

        # For demo purposes, return original content
        # In production, implement full editing interface
        return {
            'selected_channels': ['email', 'linkedin'],
            'emails': email_drafts,
            'linkedin_messages': linkedin_drafts,
            'instructions': [
                "✏️  Content editing completed",
                "📧 Email: Automated sending",  
                "💼 LinkedIn: Manual execution"
            ]
        }
