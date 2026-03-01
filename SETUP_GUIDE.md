# Communication Monitor Setup Guide

## Overview
This system monitors Gmail, LinkedIn, and WhatsApp for new messages and automatically categorizes them.

## Installation

### 1. Install Dependencies
```bash
pip install fastapi uvicorn requests python-dotenv openai pywhatkit schedule
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
pip install linkedin-api
```

### 2. Gmail API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable **Gmail API**
4. Go to **Credentials** → **Create Credentials** → **OAuth 2.0 Client ID**
5. Application type: **Desktop app**
6. Download as `credentials.json`
7. Place `credentials.json` in `D:\AI_Employee_Vault\`

### 3. LinkedIn Setup

1. Create `.env` file in project root (copy from `.env.example`)
2. Add your LinkedIn credentials:
   ```
   LINKEDIN_USERNAME=your_email@example.com
   LINKEDIN_PASSWORD=your_password
   ```

**Note:** LinkedIn doesn't have an official public API. This uses `linkedin-api` package which may have limitations.

### 4. First Run

```bash
python gmail_monitor.py
```

- Browser will open for Google login
- Grant Gmail read permissions
- `token.pickle` will be created automatically

### 5. Run Full Monitor

```bash
python monitor.py
```

## Folder Structure

```
AI_Employee_Vault/
├── Inbox/              # New tasks arrive here
├── Pending_Approval/   # Awaiting human approval
├── Approved/           # Ready to execute
├── Rejected/           # Declined tasks
├── Needs_Action/       # Action items created by watchers
├── Logs/               # Activity logs
├── Plans/              # Execution plans
└── Done/               # Completed tasks
```

## Message Categorization

| Category | Description | Action |
|----------|-------------|--------|
| **Important** | Urgent keywords (ASAP, deadline, emergency) | Flag for review |
| **Action Required** | Needs response (reply, review, approve) | Create action file in Needs_Action |
| **Informational** | General updates | Log only |

## Usage Examples

### Check Gmail Only
```bash
python gmail_monitor.py
```

### Check LinkedIn Only
```bash
python -c "from linkedin_watcher import LinkedInWatcher; w = LinkedInWatcher('.', 'user', 'pass'); print(w.check_for_updates())"
```

### Run Continuous Monitoring
```bash
python -c "from monitor import main; main()"
```

## Troubleshooting

### Gmail API Error
- Ensure `credentials.json` is in project root
- Delete `token.pickle` and re-authenticate

### LinkedIn API Error
- Check credentials in `.env`
- LinkedIn may block automated logins - use with caution

### Import Errors
```bash
pip install --upgrade google-api-python-client linkedin-api
```

## Security Notes

⚠️ **Never commit `.env` or `credentials.json` to version control**

⚠️ Store passwords securely - consider using environment variables or a secrets manager

⚠️ Gmail API has rate limits - don't check too frequently

## Next Steps

1. Set up WhatsApp monitoring (requires Twilio or WhatsApp Business API)
2. Add AI-powered message summarization
3. Create auto-reply templates
4. Set up scheduled monitoring with Windows Task Scheduler
