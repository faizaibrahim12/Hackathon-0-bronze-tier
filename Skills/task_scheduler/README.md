# Task Scheduler Agent Skill

## Overview
Sets up and manages scheduled tasks using Windows Task Scheduler to run watchers periodically, daily LinkedIn post checks, and other recurring activities.

## Prerequisites
1. Windows operating system
2. Python 3.x
3. Administrative privileges to create scheduled tasks (for SYSTEM account tasks)
4. Access to your Obsidian vault

## Features
- **Task Creation**: Create scheduled tasks for periodic execution of agent skills
- **Task Management**: Enable, disable, delete, and monitor scheduled tasks
- **Default Schedules**: Pre-configured schedules for Silver Tier functionality
- **On-Demand Execution**: Run scheduled tasks immediately when needed
- **Status Monitoring**: Check the status of scheduled tasks
- **Import/Export**: Export and import task definitions as XML

## Installation
No special dependencies required. The scheduler uses Windows schtasks.exe and built-in Python libraries.

## Usage

### Basic Usage
```python
from task_scheduler import TaskScheduler

# Initialize the scheduler
scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")

# Create a scheduled task
success = scheduler.create_scheduled_task(
    task_name="GmailWatcher",
    task_description="Monitor Gmail for new emails every 10 minutes",
    program_path="C:\\Python39\\python.exe",
    arguments="D:\\AI_Employee_Vault\\Skills\\gmail_watcher\\gmail_watcher_service.py",
    trigger_type="minute",
    interval=10,
    start_time="00:00"
)
```

### Setting Up Default Schedules
```python
# Set up all default schedules for Silver Tier
success = scheduler.setup_default_schedules()
```

### Managing Tasks
```python
# Get the status of a specific task
status = scheduler.get_task_status("GmailWatcher")
print(status)

# Enable or disable a task
scheduler.enable_scheduled_task("GmailWatcher")
scheduler.disable_scheduled_task("GmailWatcher")

# Delete a task
scheduler.delete_scheduled_task("GmailWatcher")

# Run a task immediately
scheduler.run_task_now("GmailWatcher")
```

### Listing Tasks
```python
# List all AI Employee related tasks
tasks = scheduler.list_ai_employee_tasks()
for task in tasks:
    print(f"Task: {task['task_name']}, Status: {task['status']}")
```

## Task Configuration

### Trigger Types
- `minute`: Run every N minutes
- `hourly`: Run every N hours
- `daily`: Run every N days
- `weekly`: Run every N weeks
- `onstart`: Run at system startup
- `onlogon`: Run at user logon

### User Accounts
- `SYSTEM`: Runs with highest privileges (default)
- Specific user: Run under a specific user account

## Default Schedule Setup
The `setup_default_schedules()` method creates these tasks:

1. **Gmail Watcher**
   - Frequency: Every 10 minutes
   - Purpose: Monitor Gmail for new emails
   - Starts immediately

2. **LinkedIn Watcher**
   - Frequency: Every 30 minutes
   - Purpose: Monitor LinkedIn for new notifications
   - Starts 5 minutes after Gmail watcher

3. **LinkedIn Poster**
   - Frequency: Daily at 8:00 AM
   - Purpose: Check for pending LinkedIn post approvals
   - Morning check for approvals

4. **Approval Workflow**
   - Frequency: Every 15 minutes
   - Purpose: Monitor for pending approvals
   - Starts 2 minutes after Gmail watcher

## Security Considerations
- Tasks running as SYSTEM have full system access
- Ensure scripts being scheduled are trusted
- Administrative privileges may be required for task creation
- Review task definitions before importing from XML

## Troubleshooting

### Common Issues:
1. **Permission Denied**: Ensure you have administrative privileges to create scheduled tasks
2. **Task Not Running**: Check that the script path is correct and accessible
3. **Python Not Found**: Use the full path to your Python executable
4. **Task Disabled**: Tasks may be disabled by group policy

### Verifying Task Creation:
You can verify tasks were created by opening the Windows Task Scheduler application and looking under the "AI_Employee" folder.

## Integration with Other Skills
The task scheduler integrates with:
- Gmail Watcher for periodic email monitoring
- LinkedIn Watcher for periodic LinkedIn monitoring
- LinkedIn Poster for daily approval checks
- Approval Workflow for periodic approval processing

## Task Management Best Practices
- Use descriptive names for tasks
- Include detailed descriptions
- Set appropriate trigger intervals
- Monitor task execution status
- Clean up unused tasks periodically