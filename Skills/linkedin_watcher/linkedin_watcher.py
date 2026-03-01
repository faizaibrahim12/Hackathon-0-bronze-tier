import os
import requests
import json
from datetime import datetime
import time
import hashlib
from urllib.parse import urlparse
import re

class LinkedInWatcher:
    def __init__(self, obsidian_vault_path="D:\\AI_Employee_Vault", access_token=None):
        self.obsidian_vault_path = obsidian_vault_path
        self.access_token = access_token
        self.base_url = "https://api.linkedin.com/v2"
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'X-Restli-Protocol-Version': '2.0.0',
            'Content-Type': 'application/json'
        }
        self.inbox_path = os.path.join(self.obsidian_vault_path, "Inbox")
        
        # Create inbox directory if it doesn't exist
        os.makedirs(self.inbox_path, exist_ok=True)

    def get_new_notifications(self):
        """Get new LinkedIn notifications using the API"""
        if not self.access_token:
            print("No access token provided. LinkedIn API access required.")
            return []
        
        try:
            # Get user profile to confirm access
            profile_url = f"{self.base_url}/me"
            profile_response = requests.get(profile_url, headers=self.headers)
            
            if profile_response.status_code != 200:
                print(f"Could not access LinkedIn API: {profile_response.status_code}")
                print("Note: LinkedIn's official API has limited notification access.")
                print("Consider using alternative approaches or web scraping (with caution).")
                return []
            
            # LinkedIn's v2 API has limited notification access
            # Alternative: Check for new connections, messages, etc.
            connections_url = f"{self.base_url}/connections?q=viewer&start=0&count=10"
            connections_response = requests.get(connections_url, headers=self.headers)
            
            if connections_response.status_code == 200:
                connections_data = connections_response.json()
                connections = connections_data.get('elements', [])
                
                # Format connection data similar to notifications
                notifications = []
                for conn in connections:
                    # Get the most recent connections (this is a simplified approach)
                    # In reality, we'd need to track previous state to identify NEW connections
                    notification = {
                        'type': 'New Connection',
                        'sender': conn.get('firstName', {}).get('localized', {}).get('en_US', 'Unknown') + 
                                 ' ' + conn.get('lastName', {}).get('localized', {}).get('en_US', ''),
                        'message': 'New connection request accepted or connection made',
                        'timestamp': datetime.now().isoformat(),
                        'link': f"https://www.linkedin.com/in/{conn.get('publicIdentifier', '')}"
                    }
                    
                    # Calculate hash to prevent duplicates
                    notification_hash = hashlib.md5(
                        f"{notification['type']}{notification['sender']}{notification['message']}".encode()
                    ).hexdigest()
                    notification['hash'] = notification_hash
                    
                    notifications.append(notification)
                
                return notifications
            else:
                print(f"Could not retrieve connections: {connections_response.status_code}")
                return []
                
        except Exception as e:
            print(f"Error retrieving LinkedIn notifications: {str(e)}")
            return []

    def create_obsidian_note(self, notification_data):
        """Create a markdown note in the Obsidian Inbox folder"""
        filename = f"FILE_linkedin_notification_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{notification_data['hash'][:8]}.md"
        filepath = os.path.join(self.inbox_path, filename)
        
        # Create content for the note
        content = f"""# New LinkedIn Notification

**Type:** {notification_data['type']}
**Sender:** {notification_data['sender']}
**Message:** {notification_data['message']}
**Timestamp:** {notification_data['timestamp']}

## Details
[[View on LinkedIn|{notification_data.get('link', '#')}]]

---
**Notification Hash:** {notification_data['hash']}
**Created:** {datetime.now().isoformat()}
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Created note: {filename}")
        return filepath

    def check_and_process_notifications(self):
        """Main method to check for new LinkedIn notifications and process them"""
        new_notifications = self.get_new_notifications()
        
        processed_count = 0
        for notification in new_notifications:
            # Create the obsidian note
            self.create_obsidian_note(notification)
            processed_count += 1
        
        print(f"Processed {processed_count} new LinkedIn notifications")
        return processed_count

# Alternative approach using web scraping (requires selenium)
class LinkedInWebWatcher:
    def __init__(self, obsidian_vault_path="D:\\AI_Employee_Vault", username=None, password=None):
        self.obsidian_vault_path = obsidian_vault_path
        self.username = username
        self.password = password
        self.inbox_path = os.path.join(self.obsidian_vault_path, "Inbox")
        
        # Create inbox directory if it doesn't exist
        os.makedirs(self.inbox_path, exist_ok=True)
        
        # Note: Using selenium for web scraping
        try:
            from selenium import webdriver
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.chrome.options import Options
            
            self.driver = None
            self.wait = None
        except ImportError:
            print("Selenium not installed. Install with: pip install selenium")
            print("Also requires ChromeDriver for web scraping.")

    def setup_driver(self):
        """Setup the web driver for LinkedIn scraping"""
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.support.ui import WebDriverWait
            
            chrome_options = Options()
            chrome_options.add_argument("--headless")  # Run in background
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            
            self.driver = webdriver.Chrome(options=chrome_options)
            self.wait = WebDriverWait(self.driver, 10)
            
            return True
        except Exception as e:
            print(f"Error setting up web driver: {str(e)}")
            return False

    def login_to_linkedin(self):
        """Login to LinkedIn using credentials"""
        if not self.username or not self.password:
            print("Username and password required for LinkedIn web scraping")
            return False
        
        try:
            self.driver.get("https://www.linkedin.com/login")
            
            # Find and fill login fields
            username_field = self.wait.until(EC.presence_of_element_located((By.ID, "username")))
            username_field.send_keys(self.username)
            
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys(self.password)
            
            # Submit login form
            login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            login_button.click()
            
            # Wait for login to complete
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "feed-identity-module")))
            
            return True
        except Exception as e:
            print(f"Error logging in to LinkedIn: {str(e)}")
            return False

    def get_notifications_web(self):
        """Get notifications using web scraping"""
        try:
            # Navigate to notifications page
            self.driver.get("https://www.linkedin.com/notifications/")
            
            # Wait for notifications to load
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "notifications-list")))
            
            # Find notification elements (this selector may need adjustment based on LinkedIn's current structure)
            notification_elements = self.driver.find_elements(By.CLASS_NAME, "notification-card")
            
            notifications = []
            for element in notification_elements:
                # Extract notification details (selectors may need adjustment)
                try:
                    title = element.find_element(By.CLASS_NAME, "notification-title").text
                    message = element.find_element(By.CLASS_NAME, "notification-message").text
                    timestamp = element.find_element(By.CLASS_NAME, "notification-timestamp").text
                    
                    notification = {
                        'type': 'LinkedIn Notification',
                        'sender': title,
                        'message': message,
                        'timestamp': timestamp,
                        'link': '#'  # Could extract actual link if needed
                    }
                    
                    # Calculate hash to prevent duplicates
                    notification_hash = hashlib.md5(
                        f"{notification['type']}{notification['sender']}{notification['message']}".encode()
                    ).hexdigest()
                    notification['hash'] = notification_hash
                    
                    notifications.append(notification)
                except Exception as e:
                    print(f"Error extracting notification: {str(e)}")
                    continue
            
            return notifications
        except Exception as e:
            print(f"Error getting notifications via web scraping: {str(e)}")
            return []

    def check_and_process_notifications_web(self):
        """Main method to check for new LinkedIn notifications via web scraping"""
        if not self.setup_driver():
            return 0
        
        if not self.login_to_linkedin():
            return 0
        
        new_notifications = self.get_notifications_web()
        
        processed_count = 0
        for notification in new_notifications:
            # Create the obsidian note
            self.create_obsidian_note(notification)
            processed_count += 1
        
        # Close the browser
        self.driver.quit()
        
        print(f"Processed {processed_count} new LinkedIn notifications via web scraping")
        return processed_count

    def create_obsidian_note(self, notification_data):
        """Create a markdown note in the Obsidian Inbox folder"""
        filename = f"FILE_linkedin_notification_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{notification_data['hash'][:8]}.md"
        filepath = os.path.join(self.inbox_path, filename)
        
        # Create content for the note
        content = f"""# New LinkedIn Notification

**Type:** {notification_data['type']}
**Sender:** {notification_data['sender']}
**Message:** {notification_data['message']}
**Timestamp:** {notification_data['timestamp']}

## Details
[[View on LinkedIn|{notification_data.get('link', '#')}]]

---
**Notification Hash:** {notification_data['hash']}
**Created:** {datetime.now().isoformat()}
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Created note: {filename}")
        return filepath


# Example usage
if __name__ == "__main__":
    # For API approach (requires LinkedIn API access)
    # watcher = LinkedInWatcher(access_token="YOUR_ACCESS_TOKEN_HERE")
    # watcher.check_and_process_notifications()
    
    # For web scraping approach (requires credentials)
    # web_watcher = LinkedInWebWatcher(username="YOUR_USERNAME", password="YOUR_PASSWORD")
    # web_watcher.check_and_process_notifications_web()
    
    print("LinkedIn Watcher initialized. See documentation for setup instructions.")