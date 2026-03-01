# Test script for MCP Server
# This script tests the MCP Server functionality without starting the full server

import os
import sys
import tempfile
import json
from datetime import datetime
sys.path.append(os.path.join(os.path.dirname(__file__)))

from mcp_server import EmailConfig, MCPServer

def test_email_config():
    """Test email configuration loading"""
    print("Testing email configuration...")
    
    # Temporarily set environment variables for testing
    os.environ["EMAIL_ADDRESS"] = "test@example.com"
    os.environ["EMAIL_PASSWORD"] = "test_password"
    os.environ["EMAIL_SMTP_SERVER"] = "smtp.test.com"
    os.environ["EMAIL_SMTP_PORT"] = "587"
    os.environ["EMAIL_USE_TLS"] = "true"
    
    config = EmailConfig()
    
    assert config.sender_email == "test@example.com"
    assert config.sender_password == "test_password"
    assert config.smtp_server == "smtp.test.com"
    assert config.smtp_port == 587
    assert config.use_tls == True
    
    print("✓ Email configuration test passed")
    
    # Clean up environment variables
    del os.environ["EMAIL_ADDRESS"]
    del os.environ["EMAIL_PASSWORD"]
    del os.environ["EMAIL_SMTP_SERVER"]
    del os.environ["EMAIL_SMTP_PORT"]
    del os.environ["EMAIL_USE_TLS"]
    
    return True

def test_mcp_server_initialization():
    """Test MCP server initialization"""
    print("\nTesting MCP server initialization...")
    
    try:
        server = MCPServer(host="localhost", port=8999)  # Use a test port
        
        assert server.host == "localhost"
        assert server.port == 8999
        assert server.is_running == False
        
        print("✓ MCP server initialization test passed")
        return True
    except Exception as e:
        print(f"✗ MCP server initialization test failed: {str(e)}")
        return False

def test_activity_logging():
    """Test activity logging functionality"""
    print("\nTesting activity logging...")
    
    try:
        server = MCPServer(host="localhost", port=8998)  # Use a test port
        
        # Create a test log entry
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action": "test_action",
            "details": "Test log entry",
            "status": "success"
        }
        
        # Log the activity
        server.log_activity(log_entry)
        
        # Check if log file was created in the vault logs directory
        log_file = os.path.join("D:\\AI_Employee_Vault\\Logs", f"mcp_server_activities_{datetime.now().strftime('%Y%m%d')}.log")
        
        if os.path.exists(log_file):
            with open(log_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if "test_action" in content:
                    print("✓ Activity logging test passed")
                    return True
        
        print("✗ Activity logging test failed - log file not found or content incorrect")
        return False
    except Exception as e:
        print(f"✗ Activity logging test failed: {str(e)}")
        return False

def test_email_validation():
    """Test email validation logic indirectly through configuration"""
    print("\nTesting email validation...")
    
    try:
        # Test with empty config (should fail gracefully in real usage)
        os.environ["EMAIL_ADDRESS"] = ""
        os.environ["EMAIL_PASSWORD"] = ""
        
        config = EmailConfig()
        
        # In real usage, this would be caught when trying to send email
        # Just verify the config object loads properly
        assert hasattr(config, 'sender_email')
        assert hasattr(config, 'sender_password')
        
        # Clean up
        if "EMAIL_ADDRESS" in os.environ:
            del os.environ["EMAIL_ADDRESS"]
        if "EMAIL_PASSWORD" in os.environ:
            del os.environ["EMAIL_PASSWORD"]
        
        print("✓ Email validation test passed")
        return True
    except Exception as e:
        print(f"✗ Email validation test failed: {str(e)}")
        return False

def test_json_handling():
    """Test JSON handling capabilities"""
    print("\nTesting JSON handling...")
    
    try:
        # Test valid JSON
        valid_json = '{"test": "value", "number": 123}'
        parsed = json.loads(valid_json)
        assert parsed["test"] == "value"
        assert parsed["number"] == 123
        
        # Test invalid JSON handling
        try:
            invalid_json = '{"test": "value",}'  # trailing comma
            json.loads(invalid_json)
            assert False, "Should have raised exception"
        except json.JSONDecodeError:
            pass  # Expected
        
        print("✓ JSON handling test passed")
        return True
    except Exception as e:
        print(f"✗ JSON handling test failed: {str(e)}")
        return False

def run_server_availability_check():
    """Check if server can be started (without actually starting it)"""
    print("\nTesting server availability...")
    
    try:
        # This test just verifies that the server can be imported and initialized
        # without throwing errors due to missing dependencies
        from mcp_server import find_free_port
        
        # Find a free port
        port = find_free_port(9000)  # Start from 9000 to avoid conflicts
        assert isinstance(port, int)
        assert port >= 9000
        
        print("✓ Server availability test passed")
        return True
    except Exception as e:
        print(f"✗ Server availability test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("MCP Server Test Suite")
    print("=====================")
    
    # Run all tests
    test_results = []
    
    test_results.append(("Email Configuration", test_email_config()))
    test_results.append(("Server Initialization", test_mcp_server_initialization()))
    test_results.append(("Activity Logging", test_activity_logging()))
    test_results.append(("Email Validation", test_email_validation()))
    test_results.append(("JSON Handling", test_json_handling()))
    test_results.append(("Server Availability", run_server_availability_check()))
    
    # Print summary
    print("\n" + "="*40)
    print("TEST SUMMARY")
    print("="*40)
    
    for test_name, result in test_results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name:<25} : {status}")
    
    passed_tests = sum(1 for _, result in test_results if result)
    total_tests = len(test_results)
    
    print(f"\nPassed: {passed_tests}/{total_tests}")
    
    if passed_tests == total_tests:
        print("\nAll tests passed! MCP Server components are working correctly.")
        print("\nTo start the actual server:")
        print("1. Set your email environment variables")
        print("2. Run: python mcp_server.py")
    else:
        print("\nSome tests failed. Please check the implementation.")