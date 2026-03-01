# Task Scheduler Agent Skill

## Purpose
Sets up and manages scheduled tasks using Windows Task Scheduler to run watchers periodically, daily LinkedIn post checks, and other recurring activities.

## Functionality
- Creates scheduled tasks for periodic execution of agent skills
- Configures tasks to run Gmail watcher every 10 minutes
- Configures tasks to run LinkedIn watcher every 30 minutes
- Configures daily LinkedIn post checks
- Manages existing scheduled tasks (update, delete, enable, disable)
- Provides status information about scheduled tasks

## Input Parameters
- Task name and description
- Execution frequency (minute, hourly, daily, weekly)
- Start time and recurrence pattern
- Program/script to execute with arguments
- User account to run the task under

## Output
- Creates scheduled tasks in Windows Task Scheduler
- Provides status information about scheduled tasks
- Logs task execution results

## Dependencies
- Windows Task Scheduler (schtasks.exe)
- Python subprocess module
- Proper permissions to create scheduled tasks