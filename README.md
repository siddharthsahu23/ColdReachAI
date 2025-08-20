# ColdReach AI - Automated Job Outreach System

🎯 **AI-powered job outreach automation using Portia AI framework**

ColdReach AI is a multi-agent system that automates personalized job outreach by analyzing resumes, matching job opportunities, generating customized cold emails, and managing the entire outreach process with human-in-the-loop approval.

## 🚀 Features

- **📄 Resume Analysis**: AI-powered parsing and skill extraction from PDF/DOC files
- **🔍 Job Matching**: Intelligent job search and matching using JSearch API
- **📧 Personalized Emails**: Context-aware cold email generation with tone customization
- **👤 Human Approval**: Portia AI Clarifications for email review before sending
- **📊 Analytics**: Comprehensive tracking and reporting of outreach activities
- **🎛️ Multi-UI Support**: Both Streamlit and React interfaces

## 🏗️ Architecture

Built using **Portia AI framework** with the following agents:

1. **Resume Analyzer Agent** - Parses and extracts structured data from resumes
2. **Job Fetcher Agent** - Searches for relevant job opportunities
3. **Matcher Agent** - Calculates job-skill compatibility scores
4. **Email Generator Agent** - Creates personalized outreach emails
5. **Clarification Handler** - Manages human approval workflow
6. **Mailer Agent** - Sends approved emails via Gmail API
7. **Logger Agent** - Records all activities for analytics

## 📋 Prerequisites

- Python 3.11+
- Portia AI account and API key
- Gmail account (for email sending)
- Optional: JSearch API key (for real job data)

## 🛠️ Installation

### 1. Clone and Setup Environment

```bash
git clone <your-repo>
cd coldreach-ai
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy the template and fill in your API keys:

```bash
cp .env.template .env
```

Edit `.env` with your credentials:

```env
PORTIA_API_KEY=your_portia_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
JSEARCH_API_KEY=your_jsearch_api_key_here
DEMO_MODE=true
```

### 3. Install Additional Dependencies

For resume parsing:
```bash
python -m spacy download en_core_web_sm
```

## 🎮 Usage

### Command Line Interface

```bash
python main_coldreach_ai.py
```

Follow the prompts to:
1. Upload your resume
2. Set preferences (tone, max jobs)
3. Review and approve email drafts
4. Send approved emails

### Streamlit Web UI

```bash
streamlit run streamlit_ui.py
```

Navigate to `http://localhost:8501` for the web interface.

### React UI (Development)

```bash
cd react_ui
npm install
npm start
```

Navigate to `http://localhost:3000` for the React interface.

## 🧩 Core Components

### Portia AI Plan Structure

```json
{
  "name": "ColdReach AI Job Outreach Plan",
  "steps": [
    {"id": "parse_resume", "tool": "ResumeParserTool"},
    {"id": "extract_profile", "tool": "SkillExtractorTool"},
    {"id": "fetch_jobs", "tool": "JobSearchTool"},
    {"id": "match_jobs", "tool": "JobMatchTool"},
    {"id": "generate_emails", "tool": "EmailTemplateTool"},
    {"id": "approve_emails", "type": "clarification"},
    {"id": "send_emails", "tool": "MailerTool"},
    {"id": "log_outreach", "tool": "OutreachLogTool"}
  ]
}
```

### Tool Registry

- **ResumeParserTool**: PDF/DOC text extraction using pdfplumber
- **SkillExtractorTool**: LLM-based skill and profile extraction
- **JobSearchTool**: JSearch API integration with mock fallback
- **JobMatchTool**: Jaccard similarity-based job matching
- **EmailTemplateTool**: Context-aware email generation with tone control
- **MailerTool**: Gmail API integration with OAuth2
- **OutreachLogTool**: CSV/Google Sheets logging

## 🎛️ Configuration Options

### Email Tones
- **Professional**: Formal business language
- **Friendly**: Conversational and approachable
- **Persuasive**: Results-focused and compelling

### Supported File Formats
- PDF (recommended)
- DOC/DOCX
- Plain text

### Job Sources
- JSearch API (primary)
- RemoteOK API
- Mock data (fallback)

## 🔐 Security & Privacy

- **Human-in-the-Loop**: All emails require manual approval
- **Secure Authentication**: OAuth2 for Gmail, encrypted API keys
- **PII Protection**: Resume data is processed locally, not logged
- **Rate Limiting**: Prevents spam with configurable send limits
- **Demo Mode**: Safe testing without sending real emails

## 📊 Analytics & Reporting

The system tracks:
- Application success rates
- Email open/response rates
- Job match accuracy
- Outreach volume metrics
- Skills gap analysis

## 🧪 Testing

### Demo Mode
Set `DEMO_MODE=true` in `.env` to simulate email sending without actual delivery.

### Mock Data
Use `mock_data.py` for testing without API dependencies.

## 🚢 Production Deployment

### Requirements Checklist
- [ ] Portia AI API key configured
- [ ] Gmail OAuth2 setup completed
- [ ] JSearch API key obtained (optional)
- [ ] Production LLM provider configured
- [ ] Logging destination set up (Google Sheets/CSV)
- [ ] Rate limiting configured
- [ ] Error handling tested

### Recommended Setup
1. **LLM Provider**: Claude 3.5 Sonnet (best for coding/reasoning) or GPT-4o (fastest)
2. **Storage**: Portia Cloud for plan persistence
3. **Monitoring**: Enable Portia dashboard for observability
4. **Scaling**: Use async execution for high-volume processing

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Follow the existing code structure
4. Add tests for new tools
5. Update documentation
6. Submit a pull request

## 📚 Documentation

- **Portia AI Docs**: https://docs.portialabs.ai/
- **JSearch API**: https://www.openwebninja.com/api/jsearch  
- **Gmail API**: https://developers.google.com/gmail/api

## 🐛 Troubleshooting

### Common Issues

1. **"PORTIA_API_KEY not set"**
   - Copy `.env.template` to `.env` and add your API key

2. **Resume parsing fails**
   - Ensure file is PDF/DOC format
   - Check file size (max 10MB)
   - Try different file or plain text input

3. **No jobs found**
   - Check JSearch API key
   - Verify internet connection
   - System will fallback to mock data

4. **Email sending fails**
   - Complete Gmail OAuth2 setup
   - Check Gmail API quotas
   - Enable "Less secure apps" if needed

5. **Slow performance**
   - Try GPT-4o for faster responses
   - Reduce max_jobs parameter
   - Use async execution

## 📄 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- **Portia AI** for the agentic framework
- **Anthropic** for Claude 3.5 Sonnet LLM
- **OpenAI** for GPT-4o capabilities
- **JSearch** for job data API

## 📞 Support

For issues and questions:
- Open a GitHub issue
- Check Portia AI Discord community
- Review the troubleshooting guide above

---

**Built with ❤️ using Portia AI framework**

*ColdReach AI demonstrates the power of multi-agent systems for automating complex business workflows while maintaining human oversight and control.*
