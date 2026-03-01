# AI Employee Vault - Communication Monitor

A Silver Tier AI assistant that monitors Gmail, LinkedIn, and WhatsApp for new messages, categorizes them, and creates action plans.

## Features

- **Gmail Monitoring**: Reads unread emails using Gmail API
- **LinkedIn Monitoring**: Checks for new messages and job opportunities
- **Message Categorization**: Automatically categorizes messages as:
  - **Important**: Urgent keywords (ASAP, deadline, emergency)
  - **Action Required**: Needs response (reply, review, approve)
  - **Informational**: General updates
- **Workflow Integration**: Moves tasks through folders based on status
- **Logging**: All activities logged to `Logs/` folder

## Folder Structure

```
AI_Employee_Vault/
├── Inbox/              # New tasks arrive here
├── Pending_Approval/   # Awaiting human approval (sensitive actions)
├── Approved/           # Ready to execute
├── Rejected/           # Declined tasks
├── Needs_Action/       # Action items created by watchers
├── Logs/               # Activity logs
├── Plans/              # Execution plans (Plan_YYYY-MM-DD.md)
└── Done/               # Completed tasks
```

## Quick Start

### 1. Install Dependencies

```bash
pip install fastapi uvicorn requests python-dotenv openai pywhatkit schedule
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
pip install linkedin-api
```

### 2. Gmail API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Enable **Gmail API**
3. Create OAuth 2.0 credentials (Desktop app)
4. Download as `credentials.json`
5. Place in project root

### 3. Configure Environment

Create `.env` file:
```bash
LINKEDIN_USERNAME=your_email@example.com
LINKEDIN_PASSWORD=your_password
OPENAI_API_KEY=your_api_key
```

### 4. First Run

```bash
python gmail_monitor.py
```

Browser will open for Google authentication.

### 5. Run Full Monitor

```bash
python monitor.py
```

## Scripts

| Script | Purpose |
|--------|---------|
| `gmail_monitor.py` | Check Gmail unread emails |
| `linkedin_watcher.py` | Monitor LinkedIn messages |
| `base_watcher.py` | Base class for all watchers |
| `monitor.py` | Main entry point - runs all monitors |

## Workflow Rules

1. **External communications** → Require approval → `Pending_Approval`
2. **Financial actions** → Require approval → `Pending_Approval`
3. **LinkedIn posts** → Require approval → `Pending_Approval`
4. **Safe actions** → `Needs_Action`
5. **Approved items** → Execute → `Done`
6. **Rejected items** → Log reason → `Rejected`

## Example Plan Output

```markdown
# Plan_2026-02-16.md

## Task: Reply to LinkedIn Job Opportunity

**Priority:** High  
**Estimated Time:** 30 minutes

### Steps
1. Review job description
2. Check availability
3. Draft response
4. Submit for approval
5. Send via LinkedIn

### Status
- [ ] Pending approval
- [ ] In progress
- [ ] Completed
```

## Logs

Activity logs are saved to `Logs/watcher_YYYY-MM-DD.log`:
```
[2026-02-16 10:30:00] [INFO] Starting GmailWatcher
[2026-02-16 10:30:05] [INFO] New Action Required item detected
[2026-02-16 10:30:06] [INFO] Created action file for email
```

## Security

- ⚠️ Never commit `.env` or `credentials.json`
- ⚠️ Store passwords securely
- ⚠️ Gmail API has rate limits

## Setup Guide

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup instructions.
