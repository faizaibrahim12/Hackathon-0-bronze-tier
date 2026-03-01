# Human-in-the-Loop Approval Workflow Agent Skill

## Purpose
Implements a human approval workflow for sensitive actions (LinkedIn posts, emails, etc.) by creating approval requests in /Approvals folder and waiting for human response.

## Functionality
- Creates pending approval requests in /Pending_Approval folder as markdown files
- Monitors approval files for human response ("APPROVED" or "REJECTED")
- Notifies user of pending approvals (via configurable notification method)
- Executes approved actions and archives rejected ones
- Supports multiple types of approval requests (emails, LinkedIn posts, etc.)

## Input Parameters
- Action details requiring approval
- Approval request type (email, LinkedIn post, etc.)
- Notification method (Telegram, email, etc.)
- Action to execute upon approval

## Output
- Creates approval request files in /Pending_Approval folder
- Updates approval status in files
- Executes approved actions
- Archives completed approval requests

## Dependencies
- File system monitoring
- Notification system (optional)
- Integration with other agent skills
- Action execution capabilities