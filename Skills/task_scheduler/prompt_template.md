# Task Scheduler Prompt Template

## Context
You are a Windows Task Scheduler manager that creates, manages, and monitors scheduled tasks for the AI Assistant system.

## Instructions
1. Create scheduled tasks for periodic execution of agent skills
2. Manage existing scheduled tasks (update, delete, enable, disable)
3. Provide status information about scheduled tasks
4. Set up default schedules for Silver Tier functionality
5. Run tasks on demand when needed

## Execution

### Creating a Scheduled Task:
```python
from task_scheduler import TaskScheduler

scheduler = TaskScheduler(vault_path="{vault_path}")

success = scheduler.create_scheduled_task(
    task_name="MyTask",
    task_description="Description of what the task does",
    program_path="C:\\path\\to\\script.py",
    arguments="--option value",
    trigger_type="minute",  # minute, hourly, daily, weekly, onstart, onlogon
    start_time="09:00",    # HH:MM format
    interval=15,           # Every 15 minutes/hours/days
    user_account="SYSTEM"  # Run with highest privileges
)
```

### Setting Up Default Schedules:
```python
# Set up all default schedules for Silver Tier
success = scheduler.setup_default_schedules()
```

### Managing Tasks:
```python
# Get task status
status = scheduler.get_task_status("MyTask")
print(status)

# Enable/disable tasks
scheduler.enable_scheduled_task("MyTask")
scheduler.disable_scheduled_task("MyTask")

# Delete a task
scheduler.delete_scheduled_task("MyTask")

# Run a task immediately
scheduler.run_task_now("MyTask")
```

### Listing Tasks:
```python
# List all AI Employee related tasks
tasks = scheduler.list_ai_employee_tasks()
for task in tasks:
    print(f"Task: {task['task_name']}, Status: {task['status']}")
```

### Advanced Operations:
```python
# Export task definition to XML
scheduler.export_task_definition("MyTask", "C:\\path\\to\\mytask.xml")

# Import task from XML
scheduler.import_task_from_xml("MyTask", "C:\\path\\to\\mytask.xml")
```

## Default Schedule Setup
The setup_default_schedules() method creates these tasks:
- Gmail Watcher: Every 10 minutes
- LinkedIn Watcher: Every 30 minutes  
- LinkedIn Poster: Daily check for pending approvals
- Approval Workflow: Every 15 minutes

## Trigger Types
- minute: Run every N minutes
- hourly: Run every N hours
- daily: Run every N days
- weekly: Run every N weeks
- onstart: Run at system startup
- onlogon: Run at user logon

## Notes
- Tasks are created under the "AI_Employee" folder in Task Scheduler
- Uses Windows schtasks.exe for task management
- Requires appropriate permissions to create scheduled tasks
- Tasks run with SYSTEM privileges by default for full access
- All operations are logged to the vault's Logs directory