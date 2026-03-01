# Task Scheduler Service
# Provides an interface to manage scheduled tasks

import os
import sys
import time
import logging
from datetime import datetime

# Add the current directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__)))

from task_scheduler import TaskScheduler

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "task_scheduler_service.log")),
        logging.StreamHandler()
    ]
)

def display_menu():
    """Display the menu options"""
    print("\nTask Scheduler Service")
    print("======================")
    print("1. List all AI Employee tasks")
    print("2. Create a new scheduled task")
    print("3. Get task status")
    print("4. Enable a task")
    print("5. Disable a task")
    print("6. Delete a task")
    print("7. Run a task now")
    print("8. Set up default Silver Tier schedules")
    print("9. Exit")
    print("")

def get_user_choice():
    """Get user choice from menu"""
    try:
        choice = input("Enter your choice (1-9): ").strip()
        return int(choice)
    except ValueError:
        return -1

def handle_list_tasks(scheduler):
    """Handle listing tasks"""
    print("\nListing all AI Employee tasks...")
    tasks = scheduler.list_ai_employee_tasks()
    
    if not tasks:
        print("No AI Employee tasks found.")
    else:
        print(f"\nFound {len(tasks)} AI Employee task(s):")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task['task_name']}")
            print(f"   Status: {task['status']}")
            print(f"   Next Run: {task['next_run_time']}")
            print(f"   State: {task['scheduled_task_state']}")
            print("")

def handle_create_task(scheduler):
    """Handle creating a new task"""
    print("\nCreating a new scheduled task...")
    
    task_name = input("Enter task name: ").strip()
    if not task_name:
        print("Task name cannot be empty.")
        return
    
    task_description = input("Enter task description: ").strip()
    if not task_description:
        print("Task description cannot be empty.")
        return
    
    program_path = input("Enter program/script path: ").strip()
    if not program_path or not os.path.exists(program_path):
        print("Program path does not exist.")
        return
    
    arguments = input("Enter arguments (optional): ").strip()
    
    print("\nSelect trigger type:")
    print("1. minute")
    print("2. hourly") 
    print("3. daily")
    print("4. weekly")
    print("5. onstart")
    print("6. onlogon")
    
    trigger_choice = input("Enter choice (1-6): ").strip()
    trigger_map = {"1": "minute", "2": "hourly", "3": "daily", "4": "weekly", "5": "onstart", "6": "onlogon"}
    trigger_type = trigger_map.get(trigger_choice, "daily")
    
    start_time = input("Enter start time (HH:MM, e.g., 09:00): ").strip()
    if not start_time:
        start_time = "09:00"
    
    interval_input = input("Enter interval (default 1): ").strip()
    interval = int(interval_input) if interval_input.isdigit() else 1
    
    user_account = input("Enter user account (default SYSTEM): ").strip()
    if not user_account:
        user_account = "SYSTEM"
    
    success = scheduler.create_scheduled_task(
        task_name=task_name,
        task_description=task_description,
        program_path=program_path,
        arguments=arguments,
        trigger_type=trigger_type,
        start_time=start_time,
        interval=interval,
        user_account=user_account
    )
    
    if success:
        print(f"Task '{task_name}' created successfully.")
    else:
        print(f"Failed to create task '{task_name}'.")

def handle_get_task_status(scheduler):
    """Handle getting task status"""
    task_name = input("\nEnter task name to check status: ").strip()
    if not task_name:
        print("Task name cannot be empty.")
        return
    
    status = scheduler.get_task_status(task_name)
    if status:
        print(f"\nTask: {status['task_name']}")
        print(f"Status: {status['status']}")
        print(f"Next Run Time: {status['next_run_time']}")
        print(f"Scheduled Task State: {status['scheduled_task_state']}")
        print(f"Author: {status['author']}")
        print(f"Triggers: {status['triggers']}")
    else:
        print(f"Task '{task_name}' not found or error occurred.")

def handle_enable_task(scheduler):
    """Handle enabling a task"""
    task_name = input("\nEnter task name to enable: ").strip()
    if not task_name:
        print("Task name cannot be empty.")
        return
    
    success = scheduler.enable_scheduled_task(task_name)
    if success:
        print(f"Task '{task_name}' enabled successfully.")
    else:
        print(f"Failed to enable task '{task_name}'.")

def handle_disable_task(scheduler):
    """Handle disabling a task"""
    task_name = input("\nEnter task name to disable: ").strip()
    if not task_name:
        print("Task name cannot be empty.")
        return
    
    success = scheduler.disable_scheduled_task(task_name)
    if success:
        print(f"Task '{task_name}' disabled successfully.")
    else:
        print(f"Failed to disable task '{task_name}'.")

def handle_delete_task(scheduler):
    """Handle deleting a task"""
    task_name = input("\nEnter task name to delete: ").strip()
    if not task_name:
        print("Task name cannot be empty.")
        return
    
    confirm = input(f"Are you sure you want to delete task '{task_name}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        success = scheduler.delete_scheduled_task(task_name)
        if success:
            print(f"Task '{task_name}' deleted successfully.")
        else:
            print(f"Failed to delete task '{task_name}'.")
    else:
        print("Deletion cancelled.")

def handle_run_task_now(scheduler):
    """Handle running a task now"""
    task_name = input("\nEnter task name to run now: ").strip()
    if not task_name:
        print("Task name cannot be empty.")
        return
    
    success = scheduler.run_task_now(task_name)
    if success:
        print(f"Task '{task_name}' started successfully.")
    else:
        print(f"Failed to start task '{task_name}'.")

def handle_setup_default_schedules(scheduler):
    """Handle setting up default schedules"""
    confirm = input("\nThis will set up default schedules for Silver Tier functionality. Continue? (yes/no): ").strip().lower()
    if confirm == "yes":
        success = scheduler.setup_default_schedules()
        if success:
            print("Default schedules set up successfully.")
        else:
            print("Failed to set up default schedules.")
    else:
        print("Setup cancelled.")

def main():
    """Main function to run the Task Scheduler service"""
    print("Task Scheduler Service")
    print("======================")
    print("This service helps manage scheduled tasks for your AI Assistant.")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        print("Task Scheduler initialized successfully.")
    except Exception as e:
        print(f"Error initializing Task Scheduler: {str(e)}")
        return
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            handle_list_tasks(scheduler)
        elif choice == 2:
            handle_create_task(scheduler)
        elif choice == 3:
            handle_get_task_status(scheduler)
        elif choice == 4:
            handle_enable_task(scheduler)
        elif choice == 5:
            handle_disable_task(scheduler)
        elif choice == 6:
            handle_delete_task(scheduler)
        elif choice == 7:
            handle_run_task_now(scheduler)
        elif choice == 8:
            handle_setup_default_schedules(scheduler)
        elif choice == 9:
            print("\nExiting Task Scheduler Service...")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 9.")
        
        # Pause to let user see the result
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()