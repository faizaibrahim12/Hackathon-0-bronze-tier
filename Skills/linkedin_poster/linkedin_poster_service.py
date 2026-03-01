# Periodic LinkedIn Poster Service
# Manages LinkedIn posting and approval workflows

import time
import schedule
from linkedin_poster import LinkedInPoster
import logging
from datetime import datetime
import os

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "linkedin_poster.log")),
        logging.StreamHandler()
    ]
)

def run_linkedin_poster_cycle(access_token):
    """Function to run the LinkedIn posting cycle"""
    try:
        logging.info("Starting LinkedIn posting cycle...")
        poster = LinkedInPoster(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            access_token=access_token
        )
        
        # Process any pending approvals
        processed_count = poster.process_pending_approvals()
        logging.info(f"Processed {processed_count} pending approval requests.")
        
        # Optionally, generate a new post periodically
        # Uncomment the following lines if you want automatic post generation
        # logging.info("Generating a new post suggestion...")
        # poster.create_and_submit_post(
        #     topic="Daily Business Insight",
        #     post_type="value-tip",
        #     title="Daily Insight"
        # )
        
        logging.info("LinkedIn posting cycle completed.")
    except Exception as e:
        logging.error(f"Error during LinkedIn posting cycle: {str(e)}")

def main():
    """Main function to run the periodic LinkedIn poster service"""
    logging.info("Starting LinkedIn Poster Service...")
    
    # Get access token from user
    access_token = input("Enter your LinkedIn API access token: ").strip()
    
    # Schedule the LinkedIn posting cycle every hour to check for approvals
    schedule.every().hour.do(run_linkedin_poster_cycle, access_token)
    
    # Also run once at startup to process any existing pending approvals
    run_linkedin_poster_cycle(access_token)
    
    logging.info("LinkedIn Poster Service running. Checking for approvals every hour.")
    
    # Keep the service running
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()