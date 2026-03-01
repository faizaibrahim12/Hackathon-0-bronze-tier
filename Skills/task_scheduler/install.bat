@echo off
echo Setting up Task Scheduler...

echo No additional dependencies required for Task Scheduler.
echo This skill uses Windows schtasks.exe and built-in Python libraries.

echo.
echo Task Scheduler setup complete.
echo.
echo To test the Task Scheduler, run:
echo python test_task_scheduler.py
echo.
echo To run the Task Scheduler service, run:
echo python task_scheduler_service.py
echo.
echo NOTE: Creating scheduled tasks may require administrative privileges.
echo Run the command prompt as administrator when creating tasks.
echo.
echo The service provides a menu-driven interface to:
echo   - List all AI Employee tasks
echo   - Create new scheduled tasks
echo   - Check task status
echo   - Enable/disable tasks
echo   - Delete tasks
echo   - Run tasks immediately
echo   - Set up default Silver Tier schedules
echo.

pause