# ColdReach AI - Deployment Checklist

## Environment Setup
- [ ] Python 3.11+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Spacy model downloaded (`python -m spacy download en_core_web_sm`)

## API Keys Configuration
- [ ] Portia AI API key obtained from app.portialabs.ai
- [ ] LLM provider key (OpenAI or Anthropic) configured
- [ ] JSearch API key obtained (optional, has free tier)
- [ ] Gmail OAuth2 credentials set up
- [ ] `.env` file created from template

## Testing
- [ ] Demo mode tested (`DEMO_MODE=true`)
- [ ] Resume upload functionality verified
- [ ] Mock data workflow completed
- [ ] Email draft generation working
- [ ] Clarification system tested

## Production Readiness
- [ ] Real API keys configured
- [ ] Gmail OAuth2 flow completed
- [ ] Error handling verified
- [ ] Rate limiting configured
- [ ] Logging destination set up
- [ ] Security review completed

## UI Deployment
- [ ] Streamlit UI tested (`streamlit run streamlit_ui.py`)
- [ ] React UI built and tested (optional)
- [ ] UI properly connected to backend

## Monitoring
- [ ] Portia dashboard access verified
- [ ] Log files location confirmed
- [ ] Analytics collection working
- [ ] Error alerting configured

## Documentation
- [ ] README.md reviewed
- [ ] API documentation current
- [ ] User guide prepared
- [ ] Troubleshooting guide available

---
**Deployment Date**: ___________
**Deployed By**: ___________
**Version**: 1.0.0
