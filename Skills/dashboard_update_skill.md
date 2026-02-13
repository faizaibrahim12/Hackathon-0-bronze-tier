# Dashboard Update Skill

This skill updates the Dashboard.md file after every task or processing.

## Functionality:
- Update "Last checked" to current time (e.g. February 14, 2026 01:15 AM PKT)
- Update "Pending actions" to number of .md files in Needs_Action/
- Update "Needs approval" to number of files in Pending_Approval/
- Add bullet in ## Recent Activity:
  - [time] Processed [type]: [details]

## Implementation:

import re
from pathlib import Path
from datetime import datetime

def update_dashboard(activity_type, details):
    """
    Updates the dashboard with current status and activity
    
    Args:
        activity_type (str): Type of activity (e.g., 'file drop', 'approval')
        details (str): Details about the activity
    """
    dashboard_path = Path("Dashboard.md")
    
    if not dashboard_path.exists():
        # Create a basic dashboard if it doesn't exist
        initial_content = f"""# AI Employee Dashboard

## Status
- Last checked: {datetime.now().strftime("%B %d, %Y %I:%M %p PKT")}
- Pending actions: 0
- Needs approval: 0

## Recent Activity

## Quick Links
- [[Needs_Action]]
- [[Pending_Approval]]
- [[Done]]
"""
        dashboard_path.write_text(initial_content, encoding='utf-8')
    
    # Count pending actions (.md files in Needs_Action)
    needs_action_dir = Path("Needs_Action")
    needs_action_dir.mkdir(exist_ok=True)
    pending_actions = len(list(needs_action_dir.glob("*.md")))
    
    # Count files needing approval (files in Pending_Approval)
    pending_approval_dir = Path("Pending_Approval")
    pending_approval_dir.mkdir(exist_ok=True)
    needs_approval_count = len(list(pending_approval_dir.iterdir()))
    
    # Get current time
    current_time = datetime.now().strftime("%B %d, %Y %I:%M %p PKT")
    current_time_short = datetime.now().strftime("%H:%M")
    
    # Read current dashboard
    content = dashboard_path.read_text(encoding='utf-8')
    
    # Update "Last checked"
    content = re.sub(
        r'- Last checked: .*?\n',
        f'- Last checked: {current_time}\n',
        content
    )
    
    # Update "Pending actions"
    content = re.sub(
        r'- Pending actions: \d+\n',
        f'- Pending actions: {pending_actions}\n',
        content
    )
    
    # Update "Needs approval"
    content = re.sub(
        r'- Needs approval: \d+\n',
        f'- Needs approval: {needs_approval_count}\n',
        content
    )
    
    # Add to Recent Activity
    activity_line = f"- Processed {activity_type}: {details} at {current_time_short}"
    
    # Insert the new activity after the ## Recent Activity header
    lines = content.split('\n')
    new_lines = []
    
    for line in lines:
        new_lines.append(line)
        if line.startswith('## Recent Activity'):
            new_lines.append(activity_line)
    
    content = '\n'.join(new_lines)
    
    # Write updated content back to file
    dashboard_path.write_text(content, encoding='utf-8')
    
    print(f"Dashboard updated: {activity_type} - {details}")