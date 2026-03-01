
import os
import sys
import platform
from datetime import datetime
sys.path.append(os.path.join(os.path.dirname(__file__)))

from task_scheduler import TaskScheduler

def test_platform_check():
    """Test that we're on Windows platform"""
    print("Testing platform compatibility...")
    
    if platform.system() != "Windows":
        print("✗ Platform is not Windows - TaskScheduler requires Windows")
        return False
    
    print("✓ Platform is Windows - TaskScheduler compatible")
    return True

def test_scheduler_initialization():
    """Test TaskScheduler initialization"""
    print("\nTesting TaskScheduler initialization...")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        
        # Check that required directories exist
        assert os.path.exists(scheduler.vault_path), "Vault path does not exist"
        assert os.path.exists(scheduler.logs_path), "Logs path does not exist"
        
        print("✓ TaskScheduler initialized successfully")
        return True
        
    except Exception as e:
        print(f"✗ TaskScheduler initialization failed: {str(e)}")
        return False

def test_method_existence():
    """Test that required methods exist"""
    print("\nTesting method existence...")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        
        # Check that required methods exist
        methods_to_check = [
            'create_scheduled_task',
            'delete_scheduled_task',
            'enable_scheduled_task',
            'disable_scheduled_task',
            'get_task_status',
            'list_ai_employee_tasks',
            'setup_default_schedules',
            'run_task_now',
            'export_task_definition',
            'import_task_from_xml'
        ]
        
        all_methods_exist = True
        for method in methods_to_check:
            if not hasattr(scheduler, method):
                print(f"✗ Method {method} does not exist")
                all_methods_exist = False
            else:
                print(f"✓ Method {method} exists")
        
        return all_methods_exist
        
    except Exception as e:
        print(f"✗ Error checking methods: {str(e)}")
        return False

def test_parameter_validation():
    """Test parameter validation for task creation"""
    print("\nTesting parameter validation...")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        
        # Test that the create_scheduled_task method exists and has the right signature
        import inspect
        sig = inspect.signature(scheduler.create_scheduled_task)
        params = list(sig.parameters.keys())
        
        required_params = ['task_name', 'task_description', 'program_path']
        for param in required_params:
            if param not in params:
                print(f"✗ Required parameter {param} not found in create_scheduled_task")
                return False
        
        print("✓ Parameter validation passed")
        return True
        
    except Exception as e:
        print(f"✗ Error during parameter validation: {str(e)}")
        return False

def test_default_schedule_setup():
    """Test the default schedule setup method"""
    print("\nTesting default schedule setup method...")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        
        # Check that the method exists
        if not hasattr(scheduler, 'setup_default_schedules'):
            print("✗ setup_default_schedules method does not exist")
            return False
        
        # Check that the method is callable
        if not callable(getattr(scheduler, 'setup_default_schedules')):
            print("✗ setup_default_schedules is not callable")
            return False
        
        print("✓ Default schedule setup method exists and is callable")
        return True
        
    except Exception as e:
        print(f"✗ Error testing default schedule setup: {str(e)}")
        return False

def test_skill_paths_existence():
    """Test that required skill paths exist"""
    print("\nTesting skill paths existence...")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        
        # Check that the skills directory exists
        if not os.path.exists(scheduler.skills_path):
            print(f"✗ Skills directory does not exist: {scheduler.skills_path}")
            return False
        
        # Check that required skill directories exist
        required_skills = [
            "gmail_watcher",
            "linkedin_watcher", 
            "linkedin_poster",
            "approval_workflow"
        ]
        
        all_exist = True
        for skill in required_skills:
            skill_path = os.path.join(scheduler.skills_path, skill)
            if not os.path.exists(skill_path):
                print(f"✗ Required skill directory does not exist: {skill_path}")
                all_exist = False
            else:
                print(f"✓ Skill directory exists: {skill_path}")
        
        return all_exist
        
    except Exception as e:
        print(f"✗ Error testing skill paths: {str(e)}")
        return False

def test_logs_directory():
    """Test that logs directory exists and is writable"""
    print("\nTesting logs directory...")
    
    try:
        scheduler = TaskScheduler(vault_path="D:\\AI_Employee_Vault")
        
        # Check that logs directory exists
        if not os.path.exists(scheduler.logs_path):
            print(f"✗ Logs directory does not exist: {scheduler.logs_path}")
            return False
        
        # Try to create a test log file
        test_log_file = os.path.join(scheduler.logs_path, "test_task_scheduler.log")
        test_content = f"Test log entry at {datetime.now().isoformat()}\n"
        
        with open(test_log_file, 'w', encoding='utf-8') as f:
            f.write(test_content)
        
        # Verify the file was created
        if os.path.exists(test_log_file):
            print("✓ Logs directory is writable")
            
            # Clean up test file
            os.remove(test_log_file)
            return True
        else:
            print("✗ Test log file was not created")
            return False
            
    except Exception as e:
        print(f"✗ Error testing logs directory: {str(e)}")
        return False

if __name__ == "__main__":
    print("Task Scheduler Test Suite")
    print("=========================")
    
    # Check platform first
    platform_ok = test_platform_check()
    if not platform_ok:
        print("\nPlatform check failed. Task Scheduler requires Windows.")
        exit(1)
    
    # Run all other tests
    test_results = []
    
    test_results.append(("Scheduler Initialization", test_scheduler_initialization()))
    test_results.append(("Method Existence", test_method_existence()))
    test_results.append(("Parameter Validation", test_parameter_validation()))
    test_results.append(("Default Schedule Setup", test_default_schedule_setup()))
    test_results.append(("Skill Paths Existence", test_skill_paths_existence()))
    test_results.append(("Logs Directory", test_logs_directory()))
    
    # Print summary
    print("\n" + "="*40)
    print("TEST SUMMARY")
    print("="*40)
    
    for test_name, result in test_results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name:<30} : {status}")
    
    passed_tests = sum(1 for _, result in test_results if result)
    total_tests = len(test_results)
    
    print(f"\nPassed: {passed_tests}/{total_tests}")
    
    if passed_tests == total_tests:
        print("\nAll tests passed! Task Scheduler is ready for use.")
        print("\nNote: This is a dry-run test. Actual task creation requires")
        print("administrative privileges and will be performed separately.")
    else:
        print("\nSome tests failed. Please check the implementation.")