# Approval Workflow Service
# Runs the approval workflow monitoring service

import os
import sys
import time
import logging
from datetime import datetime

# Add the current directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__)))

from approval_workflow import ApprovalWorkflow

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "approval_workflow_service.log")),
        logging.StreamHandler()
    ]
)

def run_approval_monitoring():
    """Run the approval monitoring service"""
    logging.info("Starting Approval Workflow Service...")
    print("Starting Approval Workflow Service...")
    
    # Create the workflow instance
    workflow = ApprovalWorkflow(obsidian_vault_path="D:\\AI_Employee_Vault")
    
    print("Approval Workflow Service started.")
    print(f"Monitoring directory: {workflow.pending_approval_path}")
    print("Checking for pending approvals every 30 seconds...")
    print("Press Ctrl+C to stop the service")
    print("")
    
    try:
        while True:
            # Process any pending approvals
            processed_count = workflow.process_pending_approvals()
            
            if processed_count > 0:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Processed {processed_count} approval request(s)")
                logging.info(f"Processed {processed_count} approval request(s)")
            
            # Check for pending approvals to notify about
            pending_count = 0
            for filename in os.listdir(workflow.pending_approval_path):
                if filename.startswith("pending_approval_") and filename.endswith(".md"):
                    pending_count += 1
            
            if pending_count > 0:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] ALERT: {pending_count} pending approval request(s)!")
                workflow.notify_pending_approvals(method="console")
                logging.warning(f"ALERT: {pending_count} pending approval request(s)")
            
            # Wait before next check
            time.sleep(30)
            
    except KeyboardInterrupt:
        print("\nStopping Approval Workflow Service...")
        logging.info("Approval Workflow Service stopped by user")
        print("Service stopped.")
    except Exception as e:
        logging.error(f"Error in Approval Workflow Service: {str(e)}")
        print(f"Error: {str(e)}")

def main():
    """Main function to run the Approval Workflow service"""
    print("Approval Workflow Service")
    print("=========================")
    print("This service monitors for pending approval requests and processes them")
    print("when human approval is given.")
    print("")
    
    # Run the monitoring service
    run_approval_monitoring()

if __name__ == "__main__":
    main()