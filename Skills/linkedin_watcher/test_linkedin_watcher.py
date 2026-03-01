# Test script for LinkedIn Watcher
# This script tests the LinkedIn Watcher functionality

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))

from linkedin_watcher import LinkedInWatcher, LinkedInWebWatcher

def test_linkedin_watcher_api():
    """Test the LinkedIn Watcher API functionality"""
    print("Testing LinkedIn Watcher (API approach)...")
    
    # Note: This requires a valid LinkedIn API access token
    # which typically requires LinkedIn partner program access
    access_token = input("Enter your LinkedIn API access token (or press Enter to skip): ").strip()
    
    if not access_token:
        print("No access token provided, skipping API test")
        return False
    
    try:
        watcher = LinkedInWatcher(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            access_token=access_token
        )
        print("LinkedIn Watcher (API) initialized successfully")
        
        # Check for new notifications
        print("Checking for new LinkedIn notifications...")
        processed_count = watcher.check_and_process_notifications()
        
        print(f"API test completed. Processed {processed_count} notifications.")
        return True
        
    except Exception as e:
        print(f"Error during API test: {str(e)}")
        return False

def test_linkedin_watcher_web():
    """Test the LinkedIn Watcher Web Scraping functionality"""
    print("\nTesting LinkedIn Watcher (Web Scraping approach)...")
    
    username = input("Enter your LinkedIn username/email (or press Enter to skip): ").strip()
    
    if not username:
        print("No username provided, skipping web scraping test")
        return False
    
    try:
        password = input("Enter your LinkedIn password: ").strip()
        
        watcher = LinkedInWebWatcher(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            username=username,
            password=password
        )
        print("LinkedIn Watcher (Web) initialized successfully")
        
        # Check for new notifications
        print("Checking for new LinkedIn notifications via web scraping...")
        processed_count = watcher.check_and_process_notifications_web()
        
        print(f"Web scraping test completed. Processed {processed_count} notifications.")
        return True
        
    except Exception as e:
        print(f"Error during web scraping test: {str(e)}")
        return False

if __name__ == "__main__":
    print("LinkedIn Watcher Test Suite")
    print("===========================")
    
    api_success = test_linkedin_watcher_api()
    web_success = test_linkedin_watcher_web()
    
    if not api_success and not web_success:
        print("\nBoth tests failed. Please ensure you have:")
        print("1. Valid LinkedIn API credentials (for API approach), OR")
        print("2. Valid LinkedIn account credentials (for web scraping approach)")
        print("3. Properly installed dependencies (selenium, chrome driver)")
    else:
        print("\nTest completed successfully!")