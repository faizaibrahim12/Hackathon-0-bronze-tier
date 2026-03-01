import os
import subprocess
import json
import time
from datetime import datetime
from typing import Dict, List, Optional
import xml.etree.ElementTree as ET
import platform

class TaskScheduler:
    """Manages scheduled tasks using Windows Task Scheduler"""
    
    def __init__(self, vault_path: str = "D:\\AI_Employee_Vault"):
        self.vault_path = vault_path
        self.skills_path = os.path.join(vault_path, "Skills")
        self.logs_path = os.path.join(vault_path, "Logs")
        os.makedirs(self.logs_path, exist_ok=True)
        
        # Verify we're on Windows
        if platform.system() != "Windows":
            raise EnvironmentError("TaskScheduler is designed for Windows systems only")
    
    def create_scheduled_task(self, task_name: str, task_description: str, 
                             program_path: str, arguments: str = "", 
                             trigger_type: str = "daily", 
                             start_time: str = "09:00", 
                             interval: int = 1,
                             user_account: str = "SYSTEM") -> bool:
        """
        Create a scheduled task using schtasks
        
        Args:
            task_name: Name of the task
            task_description: Description of the task
            program_path: Path to the executable/script
            arguments: Arguments to pass to the program
            trigger_type: Type of trigger ('minute', 'hourly', 'daily', 'weekly', 'onstart', 'onlogon')
            start_time: Start time in HH:MM format
            interval: Interval for the trigger (e.g., every X minutes/hours/days)
            user_account: User account to run the task under
        """
        try:
            # Build the schtasks command
            cmd = [
                'schtasks',
                '/CREATE',
                '/TN', f'AI_Employee\\{task_name}',
                '/TR', f'"{program_path}" {arguments}',
                '/SC', trigger_type,
                '/ST', start_time,
                '/F'  # Force overwrite if task exists
            ]
            
            # Add interval if specified (for minute/hourly/daily/weekly)
            if trigger_type in ['minute', 'hourly', 'daily', 'weekly'] and interval > 1:
                cmd.extend(['/MO', str(interval)])
            
            # Set user account (default is SYSTEM which runs with highest privileges)
            if user_account == "SYSTEM":
                cmd.extend(['/RL', 'HIGHEST'])
            else:
                cmd.extend(['/RU', user_account])
            
            # Add description
            cmd.extend(['/SD', datetime.now().strftime('%Y/%m/%d')])
            cmd.extend(['/F'])  # Overwrite if exists
            
            # Execute the command
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            print(f"Task '{task_name}' created successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error creating task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error creating task '{task_name}': {str(e)}")
            return False

    def delete_scheduled_task(self, task_name: str) -> bool:
        """Delete a scheduled task"""
        try:
            cmd = ['schtasks', '/DELETE', '/TN', f'AI_Employee\\{task_name}', '/F']
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            print(f"Task '{task_name}' deleted successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error deleting task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error deleting task '{task_name}': {str(e)}")
            return False

    def enable_scheduled_task(self, task_name: str) -> bool:
        """Enable a scheduled task"""
        try:
            cmd = ['schtasks', '/CHANGE', '/TN', f'AI_Employee\\{task_name}', '/ENABLE']
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            print(f"Task '{task_name}' enabled successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error enabling task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error enabling task '{task_name}': {str(e)}")
            return False

    def disable_scheduled_task(self, task_name: str) -> bool:
        """Disable a scheduled task"""
        try:
            cmd = ['schtasks', '/CHANGE', '/TN', f'AI_Employee\\{task_name}', '/DISABLE']
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            print(f"Task '{task_name}' disabled successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error disabling task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error disabling task '{task_name}': {str(e)}")
            return False

    def get_task_status(self, task_name: str) -> Optional[Dict]:
        """Get the status of a scheduled task"""
        try:
            cmd = ['schtasks', '/QUERY', '/TN', f'AI_Employee\\{task_name}', '/V', '/FO', 'CSV']
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            # Parse CSV output
            lines = result.stdout.strip().split('\n')
            if len(lines) < 2:
                return None
            
            headers = lines[0].split('","')
            headers[0] = headers[0][1:]  # Remove leading quote
            headers[-1] = headers[-1][:-1]  # Remove trailing quote
            
            values = lines[1].split('","')
            values[0] = values[0][1:]  # Remove leading quote
            values[-1] = values[-1][:-1]  # Remove trailing quote
            
            # Create dictionary from headers and values
            task_info = dict(zip(headers, values))
            
            return {
                'task_name': task_info.get('TaskName', ''),
                'status': task_info.get('Status', ''),
                'next_run_time': task_info.get('Next Run Time', ''),
                'author': task_info.get('Author', ''),
                'triggers': task_info.get('Triggers', ''),
                'scheduled_task_state': task_info.get('Scheduled Task State', '')
            }
            
        except subprocess.CalledProcessError:
            # Task might not exist
            return None
        except Exception as e:
            print(f"Unexpected error getting task status for '{task_name}': {str(e)}")
            return None

    def list_ai_employee_tasks(self) -> List[Dict]:
        """List all AI Employee related tasks"""
        try:
            cmd = ['schtasks', '/QUERY', '/TN', 'AI_Employee', '/V', '/FO', 'CSV']
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            tasks = []
            lines = result.stdout.strip().split('\n')
            
            if len(lines) < 2:
                # Try querying all tasks and filtering
                cmd = ['schtasks', '/QUERY', '/V', '/FO', 'CSV']
                result = subprocess.run(cmd, capture_output=True, text=True, check=True)
                
                lines = result.stdout.strip().split('\n')
            
            if len(lines) < 2:
                return tasks
            
            headers = lines[0].split('","')
            headers[0] = headers[0][1:]  # Remove leading quote
            headers[-1] = headers[-1][:-1]  # Remove trailing quote
            
            for i in range(1, len(lines)):
                line = lines[i]
                if '"AI_Employee\\' in line:  # Only AI Employee tasks
                    values = line.split('","')
                    values[0] = values[0][1:]  # Remove leading quote
                    values[-1] = values[-1][:-1]  # Remove trailing quote
                    
                    task_info = dict(zip(headers, values))
                    
                    tasks.append({
                        'task_name': task_info.get('TaskName', ''),
                        'status': task_info.get('Status', ''),
                        'next_run_time': task_info.get('Next Run Time', ''),
                        'author': task_info.get('Author', ''),
                        'triggers': task_info.get('Triggers', ''),
                        'scheduled_task_state': task_info.get('Scheduled Task State', '')
                    })
            
            return tasks
            
        except subprocess.CalledProcessError as e:
            print(f"Error listing AI Employee tasks: {e.stderr}")
            return []
        except Exception as e:
            print(f"Unexpected error listing AI Employee tasks: {str(e)}")
            return []

    def setup_default_schedules(self) -> bool:
        """Set up default schedules for the Silver Tier AI Assistant"""
        print("Setting up default schedules for Silver Tier AI Assistant...")
        
        success_count = 0
        total_tasks = 0
        
        # 1. Gmail Watcher - every 10 minutes
        total_tasks += 1
        python_exe = os.sys.executable
        gmail_watcher_script = os.path.join(self.skills_path, "gmail_watcher", "gmail_watcher_service.py")
        
        if os.path.exists(gmail_watcher_script):
            if self.create_scheduled_task(
                task_name="GmailWatcher",
                task_description="Monitor Gmail for new emails every 10 minutes",
                program_path=python_exe,
                arguments=f'"{gmail_watcher_script}"',
                trigger_type="minute",
                interval=10,
                start_time="00:00"  # Start immediately
            ):
                print("✓ Gmail Watcher scheduled successfully")
                success_count += 1
            else:
                print("✗ Failed to schedule Gmail Watcher")
        else:
            print(f"⚠ Gmail Watcher script not found: {gmail_watcher_script}")
        
        # 2. LinkedIn Watcher - every 30 minutes
        total_tasks += 1
        linkedin_watcher_script = os.path.join(self.skills_path, "linkedin_watcher", "linkedin_watcher_service.py")
        
        if os.path.exists(linkedin_watcher_script):
            if self.create_scheduled_task(
                task_name="LinkedInWatcher",
                task_description="Monitor LinkedIn for new notifications every 30 minutes",
                program_path=python_exe,
                arguments=f'"{linkedin_watcher_script}"',
                trigger_type="minute",
                interval=30,
                start_time="00:05"  # Start 5 minutes after Gmail watcher
            ):
                print("✓ LinkedIn Watcher scheduled successfully")
                success_count += 1
            else:
                print("✗ Failed to schedule LinkedIn Watcher")
        else:
            print(f"⚠ LinkedIn Watcher script not found: {linkedin_watcher_script}")
        
        # 3. LinkedIn Poster - daily check for pending approvals
        total_tasks += 1
        linkedin_poster_script = os.path.join(self.skills_path, "linkedin_poster", "linkedin_poster_service.py")
        
        if os.path.exists(linkedin_poster_script):
            if self.create_scheduled_task(
                task_name="LinkedInPoster",
                task_description="Check for pending LinkedIn post approvals daily",
                program_path=python_exe,
                arguments=f'"{linkedin_poster_script}"',
                trigger_type="daily",
                start_time="08:00"  # Morning check
            ):
                print("✓ LinkedIn Poster scheduled successfully")
                success_count += 1
            else:
                print("✗ Failed to schedule LinkedIn Poster")
        else:
            print(f"⚠ LinkedIn Poster script not found: {linkedin_poster_script}")
        
        # 4. Approval Workflow - every 15 minutes
        total_tasks += 1
        approval_workflow_script = os.path.join(self.skills_path, "approval_workflow", "approval_workflow_service.py")
        
        if os.path.exists(approval_workflow_script):
            if self.create_scheduled_task(
                task_name="ApprovalWorkflow",
                task_description="Monitor for pending approvals every 15 minutes",
                program_path=python_exe,
                arguments=f'"{approval_workflow_script}"',
                trigger_type="minute",
                interval=15,
                start_time="00:02"  # Start 2 minutes after Gmail watcher
            ):
                print("✓ Approval Workflow scheduled successfully")
                success_count += 1
            else:
                print("✗ Failed to schedule Approval Workflow")
        else:
            print(f"⚠ Approval Workflow script not found: {approval_workflow_script}")
        
        # 5. MCP Server - on system startup (optional, as it might conflict with manual runs)
        # We won't schedule this by default as it's meant to run continuously when needed
        
        print(f"\nScheduled {success_count}/{total_tasks} tasks successfully")
        return success_count == total_tasks

    def run_task_now(self, task_name: str) -> bool:
        """Run a scheduled task immediately"""
        try:
            cmd = ['schtasks', '/RUN', '/TN', f'AI_Employee\\{task_name}']
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            print(f"Task '{task_name}' started successfully")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error running task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error running task '{task_name}': {str(e)}")
            return False

    def export_task_definition(self, task_name: str, export_path: str) -> bool:
        """Export a task definition to XML file"""
        try:
            cmd = ['schtasks', '/QUERY', '/TN', f'AI_Employee\\{task_name}', '/XML']
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            with open(export_path, 'w', encoding='utf-8') as f:
                f.write(result.stdout)
            
            print(f"Task '{task_name}' definition exported to {export_path}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error exporting task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error exporting task '{task_name}': {str(e)}")
            return False

    def import_task_from_xml(self, task_name: str, xml_path: str, user_account: str = "SYSTEM") -> bool:
        """Import a task definition from XML file"""
        try:
            cmd = [
                'schtasks',
                '/CREATE',
                '/TN', f'AI_Employee\\{task_name}',
                '/XML', xml_path,
                '/F'  # Force overwrite
            ]
            
            if user_account == "SYSTEM":
                cmd.extend(['/RL', 'HIGHEST'])
            else:
                cmd.extend(['/RU', user_account])
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            print(f"Task '{task_name}' imported from {xml_path}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"Error importing task '{task_name}': {e.stderr}")
            return False
        except Exception as e:
            print(f"Unexpected error importing task '{task_name}': {str(e)}")
            return False


# Example usage
if __name__ == "__main__":
    print("Task Scheduler initialized. See documentation for usage instructions.")