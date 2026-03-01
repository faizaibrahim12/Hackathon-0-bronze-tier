# LinkedIn Watcher Agent Skill

## Purpose
Monitors LinkedIn for new notifications and connection requests, creating formatted markdown notes in the Obsidian /Inbox folder.

## Functionality
- Checks LinkedIn every 15-30 minutes for new notifications
- Creates markdown notes with notification type, sender, message, and timestamp
- Prevents duplicate entries
- Uses LinkedIn API or web scraping approach (depending on available methods)

## Input Parameters
- LinkedIn API credentials (for authenticated access)
- Or LinkedIn session cookies (for web scraping approach)

## Output
- Creates markdown files in /Inbox folder with format: FILE_linkedin_notification_YYYYMMDD_HHMMSS.md
- Each file contains: notification type, sender, message, timestamp, and link to original notification

## Dependencies
- requests library
- BeautifulSoup (for web scraping, if needed)
- selenium (for web automation, if needed)
- datetime module