# LinkedIn Poster Agent Skill

## Overview
Automatically generates and posts valuable content on LinkedIn to generate sales/leads, with human approval required before posting.

## Prerequisites
1. LinkedIn account
2. Either LinkedIn API access (with appropriate permissions) OR LinkedIn account credentials for web automation
3. Python 3.x

## Setup

### Option 1: LinkedIn API Access (Recommended if available)
LinkedIn's official API for posting requires specific permissions:

1. Register your application at https://www.linkedin.com/developers/
2. Create a new app and obtain your API credentials
3. Request the necessary permissions (w_member_social for posting)
4. Obtain an access token with the required scopes

### Option 2: Web Automation Approach (Alternative)
If you don't have API access, you can use the web automation approach:

1. Make sure you have Chrome browser installed
2. Download ChromeDriver from https://chromedriver.chromium.org/
3. Place ChromeDriver in your PATH or in the same directory as the script

## Installation
Run the following command in the linkedin_poster directory:
```
pip install -r requirements.txt
```

## Configuration

### For API Approach:
1. Update the access_token parameter when initializing LinkedInPoster
2. Ensure your token has the required permissions for posting

### For Web Automation Approach:
1. Have your LinkedIn username and password ready
2. These will be passed as parameters to the LinkedInWebPoster class

## Usage

### Manual Execution (API approach):
```python
from linkedin_poster import LinkedInPoster

poster = LinkedInPoster(
    obsidian_vault_path="D:\\AI_Employee_Vault",
    access_token="YOUR_ACCESS_TOKEN"
)

# Generate and submit a post for approval
poster.create_and_submit_post(
    topic="Productivity Tips",
    post_type="value-tip",
    title="Weekly Productivity Tip"
)

# Process any pending approvals
poster.process_pending_approvals()
```

### As an Agent Skill
The skill can be invoked by Claude to generate and post LinkedIn content. The prompt template handles both API and web automation approaches.

## How It Works
1. The system generates valuable LinkedIn content (tips, insights, case studies)
2. Creates a pending approval request in the `/Pending_Approval` folder
3. Waits for human approval (user must write "APPROVED" or "REJECTED" in the file)
4. When approved, posts the content to LinkedIn
5. Moves the approval file to the `/Approved` folder with the posting status

## Approval Workflow
1. A markdown file is created in `/Pending_Approval` with the post content
2. The file status shows as "PENDING"
3. User reviews the content and updates the status to "APPROVED" or "REJECTED"
4. The system detects the status change and acts accordingly
5. Approved posts are published to LinkedIn; rejected posts are archived

## File Format
Pending approval files follow this naming convention:
```
pending_linkedin_post_YYYYMMDD_HHMMSS_UUID.md
```

Approved/rejected files follow this naming convention:
```
approved_linkedin_post_YYYYMMDD_HHMMSS_UUID.md
rejected_linkedin_post_YYYYMMDD_HHMMSS_UUID.md
```

## Content Types
- Value tips: Educational content that provides value to the audience
- Case studies: Real examples of success or lessons learned
- Industry insights: Analysis of trends and developments in your field

## Automation
To run the LinkedIn poster periodically, you can use Windows Task Scheduler to:
1. Generate new posts at scheduled intervals
2. Process pending approvals regularly

## Important Notes
- LinkedIn has strict policies about automated posting; use responsibly
- The approval workflow ensures human oversight of all content
- Store credentials securely and never commit them to version control
- Monitor your usage to stay within LinkedIn's terms of service

## Troubleshooting
- If using web automation, ensure ChromeDriver is properly installed
- Check that your LinkedIn credentials are correct
- Verify API access tokens are valid and have appropriate permissions
- Monitor for changes in LinkedIn's interface that might affect web automation