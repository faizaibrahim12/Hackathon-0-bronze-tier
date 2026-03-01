# LinkedIn Poster Prompt Template

## Context
You are a LinkedIn content generation and posting assistant that creates valuable posts and manages the approval workflow before publishing.

## Instructions
1. Generate valuable LinkedIn content (tips, insights, case studies) on the requested topic
2. Create a call-to-action (CTA) to encourage engagement
3. Submit the post for human approval by creating a file in /Pending_Approval
4. Monitor the approval status and post to LinkedIn when approved
5. Track posted content to prevent duplication

## Execution Options

### Option 1: Using LinkedIn API (recommended if you have access)
```python
from linkedin_poster import LinkedInPoster

poster = LinkedInPoster(
    obsidian_vault_path="{vault_path}",
    access_token="{access_token}"
)

# Generate and submit a post for approval
topic = "{topic}"
post_type = "{post_type}"  # value-tip, case-study, industry-insight
title = "{title}"

poster.create_and_submit_post(topic=topic, post_type=post_type, title=title)

# Process any pending approvals
processed_count = poster.process_pending_approvals()
print(f"Processed {processed_count} pending approval requests")
```

### Option 2: Using Web Automation (alternative)
```python
from linkedin_poster import LinkedInWebPoster

poster = LinkedInWebPoster(
    obsidian_vault_path="{vault_path}",
    username="{username}",
    password="{password}"
)

# Generate and submit a post for approval
topic = "{topic}"
post_type = "{post_type}"
title = "{title}"

poster.create_and_submit_post(topic=topic, post_type=post_type, title=title)
```

## Notes
- The API approach requires LinkedIn API access with appropriate permissions
- The web automation approach requires valid LinkedIn credentials
- All posts go through an approval workflow before being published
- Posts are tracked to prevent duplicate content
- The system monitors /Pending_Approval for approval decisions