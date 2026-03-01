# LinkedIn Watcher Agent Skill

## Overview
Monitors your LinkedIn account for new notifications and creates formatted markdown notes in the Obsidian /Inbox folder.

## Prerequisites
1. LinkedIn account
2. Either LinkedIn API access (with appropriate permissions) OR LinkedIn account credentials for web scraping
3. Python 3.x
4. Chrome browser (for web scraping approach)

## Setup

### Option 1: LinkedIn API Access (Recommended if available)
LinkedIn's official API has limited notification access, but if you have access to the appropriate endpoints:

1. Register your application at https://www.linkedin.com/developers/
2. Create a new app and obtain your API credentials
3. Request the necessary permissions (r_liteprofile, r_emailaddress, w_member_social)
4. Obtain an access token

### Option 2: Web Scraping Approach (Alternative)
If you don't have API access, you can use the web scraping approach:

1. Make sure you have Chrome browser installed
2. Download ChromeDriver from https://chromedriver.chromium.org/
3. Place ChromeDriver in your PATH or in the same directory as the script

## Installation
Run the following command in the linkedin_watcher directory:
```
pip install -r requirements.txt
```

## Configuration

### For API Approach:
1. Update the access_token parameter in your calls to LinkedInWatcher

### For Web Scraping Approach:
1. Have your LinkedIn username and password ready
2. These will be passed as parameters to the LinkedInWebWatcher class

## Usage

### Manual Execution (API approach):
```
python -c "
from linkedin_watcher import LinkedInWatcher
watcher = LinkedInWatcher(access_token='YOUR_ACCESS_TOKEN')
watcher.check_and_process_notifications()
"
```

### Manual Execution (Web scraping approach):
```
python -c "
from linkedin_watcher import LinkedInWebWatcher
watcher = LinkedInWebWatcher(username='YOUR_USERNAME', password='YOUR_PASSWORD')
watcher.check_and_process_notifications_web()
"
```

### As an Agent Skill
The skill can be invoked by Claude to monitor your LinkedIn notifications. The prompt template handles both API and web scraping approaches.

## How It Works
1. The script checks your LinkedIn account for new notifications (every 15-30 minutes when run periodically)
2. For each new notification, it extracts the type, sender, and message
3. Creates a markdown file in the `/Inbox` folder with the notification details
4. Each file is named with a timestamp and unique hash for uniqueness

## File Format
The created files follow this naming convention:
```
FILE_linkedin_notification_YYYYMMDD_HHMMSS_HASH.md
```

Content includes:
- Notification type
- Sender information
- Message content
- Timestamp
- Link to original notification
- Unique hash identifier

## Automation
To run the LinkedIn watcher periodically, you can use Windows Task Scheduler (see Silver Tier requirements for scheduling setup).

## Important Notes
- LinkedIn has strict anti-scraping policies, so use the web scraping approach responsibly
- The API approach is recommended but has limited notification access in LinkedIn's current API
- Store credentials securely and never commit them to version control
- Monitor your usage to stay within LinkedIn's terms of service

## Troubleshooting
- If using web scraping, ensure ChromeDriver is properly installed
- Check that your LinkedIn credentials are correct
- Verify API access tokens are valid and have appropriate permissions
- Monitor for changes in LinkedIn's interface that might affect web scraping