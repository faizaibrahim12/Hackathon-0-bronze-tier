# Claude Reasoning Loop Service
# Demonstrates the reasoning loop in action with sample tasks

import time
from claude_reasoning_loop import ClaudeReasoningLoop
import logging
from datetime import datetime
import os

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "claude_reasoning_loop.log")),
        logging.StreamHandler()
    ]
)

def run_reasoning_demo():
    """Run a demonstration of the Claude Reasoning Loop"""
    logging.info("Starting Claude Reasoning Loop demonstration...")
    
    try:
        reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Example 1: Simple task
        logging.info("Creating plan for simple task...")
        simple_plan = reasoning_loop.create_plan(
            goal="Set up weekly backup system",
            steps=[
                {
                    "description": "Research backup solutions",
                    "skill_ref": "research_skill",
                    "dependencies": []
                },
                {
                    "description": "Select appropriate backup tool",
                    "skill_ref": "evaluation_skill",
                    "dependencies": ["research_skill"]
                },
                {
                    "description": "Configure backup schedule",
                    "skill_ref": "configuration_skill",
                    "dependencies": ["evaluation_skill"]
                },
                {
                    "description": "Test backup system",
                    "skill_ref": "testing_skill",
                    "dependencies": ["configuration_skill"]
                }
            ],
            tools_needed=["backup_software", "storage_space"],
            estimated_time="1 day",
            potential_risks=["data_loss_during_setup", "insufficient_storage"],
            approval_needed=True
        )
        
        logging.info(f"Simple plan created: {simple_plan.id}")
        
        # Example 2: Complex task with recursive thinking
        logging.info("Creating plan for complex task using recursive thinking...")
        complex_goal = "Improve customer satisfaction score by 20%"
        complex_plan = reasoning_loop.recursive_thinking(
            goal=complex_goal,
            depth=1,
            max_depth=3
        )
        
        logging.info(f"Complex plan created: {complex_plan.id}")
        
        # Example 3: Demonstrate OODA cycle
        logging.info("Demonstrating OODA cycle integration...")
        
        # Create a plan for improving a process
        improvement_plan = reasoning_loop.create_plan(
            goal="Improve document processing efficiency"
        )
        
        # Add OODA elements
        reasoning_loop.ooda_observe(improvement_plan, "Current processing time is 2 hours per document")
        reasoning_loop.ooda_orient(improvement_plan, "Analysis shows manual steps are causing delays")
        reasoning_loop.ooda_decide(improvement_plan, "Implement automation for repetitive steps")
        reasoning_loop.ooda_act(improvement_plan, "Deploy document processing automation tool")
        
        # Add outcome
        improvement_plan.add_outcome("Reduced processing time by 60%", success=True)
        
        # Save the updated plan
        improvement_plan.save_to_file("D:\\AI_Employee_Vault")
        
        logging.info("OODA cycle demonstration completed")
        
        # Execute one of the plans (just simulating)
        logging.info("Simulating plan execution...")
        execution_success = reasoning_loop.execute_plan(simple_plan)
        logging.info(f"Plan execution result: {'SUCCESS' if execution_success else 'FAILED'}")
        
        logging.info("Claude Reasoning Loop demonstration completed successfully!")
        
        return True
        
    except Exception as e:
        logging.error(f"Error during Claude Reasoning Loop demonstration: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main function to run the Claude Reasoning Loop service"""
    logging.info("Starting Claude Reasoning Loop Service...")
    
    # Run the demonstration
    success = run_reasoning_demo()
    
    if success:
        logging.info("Service completed successfully!")
        print("Claude Reasoning Loop demonstration completed. Check the Plans folder for generated plans.")
    else:
        logging.error("Service encountered errors!")
        print("Errors occurred during the demonstration. Check the logs for details.")

if __name__ == "__main__":
    main()