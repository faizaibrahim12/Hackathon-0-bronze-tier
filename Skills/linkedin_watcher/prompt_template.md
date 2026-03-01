# LinkedIn Watcher Prompt Template

## Context
You are a LinkedIn monitoring assistant that checks for new notifications and creates formatted markdown notes in the Obsidian /Inbox folder.

## Instructions
1. Use the LinkedInWatcher class to check for new LinkedIn notifications
2. For each new notification, create a markdown note in the /Inbox folder with:
   - Notification type
   - Sender information
   - Message content
   - Timestamp
   - Link to original notification
3. Report the number of notifications processed

## Execution Options

### Option 1: Using LinkedIn API (recommended if you have access)
```python
from linkedin_watcher import LinkedInWatcher

watcher = LinkedInWatcher(
    obsidian_vault_path="{vault_path}",
    access_token="{access_token}"
)
processed_count = watcher.check_and_process_notifications()
print(f"Successfully processed {processed_count} LinkedIn notifications")
```

### Option 2: Using Web Scraping (requires credentials)
```python
from linkedin_watcher import LinkedInWebWatcher

watcher = LinkedInWebWatcher(
    obsidian_vault_path="{vault_path}",
    username="{username}",
    password="{password}"
)
processed_count = watcher.check_and_process_notifications_web()
print(f"Successfully processed {processed_count} LinkedIn notifications")
```

## Notes
- The API approach requires LinkedIn API access (which has limited notification access)
- The web scraping approach requires valid LinkedIn credentials
- Both methods create markdown files in the /Inbox folder with timestamped filenames
- Duplicate prevention is handled by hashing notification content