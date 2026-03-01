import time
import schedule
from linkedin_watcher import LinkedInWatcher, LinkedInWebWatcher
import logging
from datetime import datetime
import os

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "linkedin_watcher.log")),
        logging.StreamHandler()
    ]
)

def run_linkedin_check_api(access_token):
    """Function to run the LinkedIn check using API"""
    try:
        logging.info("Starting LinkedIn check (API)...")
        watcher = LinkedInWatcher(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            access_token=access_token
        )
        processed_count = watcher.check_and_process_notifications()
        logging.info(f"LinkedIn check (API) completed. Processed {processed_count} notifications.")
    except Exception as e:
        logging.error(f"Error during LinkedIn check (API): {str(e)}")

def run_linkedin_check_web(username, password):
    """Function to run the LinkedIn check using web scraping"""
    try:
        logging.info("Starting LinkedIn check (Web)...")
        watcher = LinkedInWebWatcher(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            username=username,
            password=password
        )
        processed_count = watcher.check_and_process_notifications_web()
        logging.info(f"LinkedIn check (Web) completed. Processed {processed_count} notifications.")
    except Exception as e:
        logging.error(f"Error during LinkedIn check (Web): {str(e)}")

def main():
    """Main function to run the periodic LinkedIn watcher"""
    logging.info("Starting LinkedIn Watcher Service...")
    
    # Get authentication method from user
    auth_method = input("Choose authentication method (api/web): ").strip().lower()
    
    if auth_method == "api":
        access_token = input("Enter your LinkedIn API access token: ").strip()
        # Schedule the LinkedIn check every 30 minutes
        schedule.every(30).minutes.do(run_linkedin_check_api, access_token)
        
        # Also run once at startup
        run_linkedin_check_api(access_token)
        
        logging.info("LinkedIn Watcher Service (API) running. Checking every 30 minutes.")
    elif auth_method == "web":
        username = input("Enter your LinkedIn username: ").strip()
        password = input("Enter your LinkedIn password: ").strip()
        # Schedule the LinkedIn check every 30 minutes
        schedule.every(30).minutes.do(run_linkedin_check_web, username, password)
        
        # Also run once at startup
        run_linkedin_check_web(username, password)
        
        logging.info("LinkedIn Watcher Service (Web) running. Checking every 30 minutes.")
    else:
        print("Invalid authentication method. Please choose 'api' or 'web'.")
        return
    
    # Keep the service running
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()