# Test script for Approval Workflow
# This script tests the Approval Workflow functionality

import os
import sys
import tempfile
import time
from datetime import datetime
sys.path.append(os.path.join(os.path.dirname(__file__)))

from approval_workflow import ApprovalWorkflow, ApprovalRequest

def test_approval_request_creation():
    """Test approval request creation"""
    print("Testing approval request creation...")
    
    try:
        # Create a temporary directory structure for testing
        vault_path = "D:\\AI_Employee_Vault"
        
        workflow = ApprovalWorkflow(obsidian_vault_path=vault_path)
        
        # Create an email approval request
        request_file = workflow.create_approval_request(
            request_type="email",
            action_details={
                "recipient": "test@example.com",
                "subject": "Test Subject",
                "body": "This is a test email body"
            },
            requester="Test System",
            priority="normal"
        )
        
        # Verify the file was created
        if os.path.exists(request_file):
            print("✓ Approval request file created successfully")
            
            # Check if the file contains expected content
            with open(request_file, 'r', encoding='utf-8') as f:
                content = f.read()
                
            if "test@example.com" in content and "Test Subject" in content:
                print("✓ Approval request contains expected content")
            else:
                print("✗ Approval request content is incorrect")
                return False
        else:
            print("✗ Approval request file was not created")
            return False
        
        # Clean up: remove the test file
        os.remove(request_file)
        
        return True
        
    except Exception as e:
        print(f"✗ Error during approval request creation test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_approval_request_class():
    """Test the ApprovalRequest class directly"""
    print("\nTesting ApprovalRequest class...")
    
    try:
        # Create an approval request directly
        request = ApprovalRequest(
            request_type="linkedin_post",
            action_details={
                "title": "Test Post",
                "content": "This is a test LinkedIn post",
                "audience": "network"
            },
            requester="LinkedIn Bot",
            priority="high"
        )
        
        # Verify the request has required attributes
        assert hasattr(request, 'id')
        assert hasattr(request, 'request_type')
        assert hasattr(request, 'action_details')
        assert hasattr(request, 'created_at')
        assert request.status == "PENDING"
        
        # Convert to markdown and verify it contains expected elements
        md_content = request.to_markdown()
        
        if "Test Post" in md_content and "LinkedIn Bot" in md_content and "high" in md_content:
            print("✓ ApprovalRequest class works correctly")
            return True
        else:
            print("✗ ApprovalRequest markdown content is incomplete")
            return False
            
    except Exception as e:
        print(f"✗ Error during ApprovalRequest test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_action_executor_registration():
    """Test registering custom action executors"""
    print("\nTesting action executor registration...")
    
    try:
        workflow = ApprovalWorkflow(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Define a test executor function
        def test_executor(action_details):
            print(f"Executing test action: {action_details}")
            return True
        
        # Register the executor
        workflow.register_executor("test_action", test_executor)
        
        # Verify it was registered
        if "test_action" in workflow.action_executors:
            print("✓ Action executor registered successfully")
            
            # Test that the executor can be called
            result = workflow.action_executors["test_action"]({"test": "data"})
            if result is True:
                print("✓ Action executor executed successfully")
                return True
            else:
                print("✗ Action executor did not return expected result")
                return False
        else:
            print("✗ Action executor was not registered")
            return False
            
    except Exception as e:
        print(f"✗ Error during action executor test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_extract_action_details():
    """Test the action details extraction function"""
    print("\nTesting action details extraction...")
    
    try:
        workflow = ApprovalWorkflow(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Create a temporary approval file for testing
        test_content = """
# Approval Request
**To:** test@example.com
**Subject:** Test Subject
```
This is a test body
```
"""
        
        temp_file = os.path.join(workflow.pending_approval_path, "temp_test_file.md")
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write(test_content)
        
        # Extract action details
        details = workflow.extract_action_details_from_file(temp_file)
        
        # Verify extracted details
        if details.get('recipient') == 'test@example.com' and details.get('subject') == 'Test Subject':
            print("✓ Action details extracted correctly")
            
            # Clean up
            os.remove(temp_file)
            return True
        else:
            print("✗ Action details extraction failed")
            
            # Clean up
            os.remove(temp_file)
            return False
            
    except Exception as e:
        print(f"✗ Error during action details extraction test: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # Try to clean up even if there was an error
        try:
            temp_file = os.path.join("D:\\AI_Employee_Vault\\Pending_Approval", "temp_test_file.md")
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except:
            pass
        
        return False

def test_notification_system():
    """Test the notification system"""
    print("\nTesting notification system...")
    
    try:
        workflow = ApprovalWorkflow(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Test console notification
        workflow.notify_pending_approvals(method="console")
        print("✓ Console notification test completed")
        
        # The email notification would require MCP server setup
        # For this test, we'll just verify the method exists
        if hasattr(workflow, 'notify_pending_approvals'):
            print("✓ Notification system methods exist")
            return True
        else:
            print("✗ Notification system methods missing")
            return False
            
    except Exception as e:
        print(f"✗ Error during notification system test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_directory_structure():
    """Test that required directories exist"""
    print("\nTesting directory structure...")
    
    try:
        workflow = ApprovalWorkflow(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Check that required directories exist
        dirs_to_check = [
            workflow.pending_approval_path,
            workflow.approved_path,
            workflow.rejected_path
        ]
        
        all_exist = True
        for dir_path in dirs_to_check:
            if not os.path.exists(dir_path):
                print(f"✗ Directory does not exist: {dir_path}")
                all_exist = False
            else:
                print(f"✓ Directory exists: {dir_path}")
        
        return all_exist
        
    except Exception as e:
        print(f"✗ Error during directory structure test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Approval Workflow Test Suite")
    print("============================")
    
    # Run all tests
    test_results = []
    
    test_results.append(("Directory Structure", test_directory_structure()))
    test_results.append(("Approval Request Class", test_approval_request_class()))
    test_results.append(("Approval Request Creation", test_approval_request_creation()))
    test_results.append(("Action Executor Registration", test_action_executor_registration()))
    test_results.append(("Action Details Extraction", test_extract_action_details()))
    test_results.append(("Notification System", test_notification_system()))
    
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
        print("\nAll tests passed! Approval Workflow is working correctly.")
    else:
        print("\nSome tests failed. Please check the implementation.")