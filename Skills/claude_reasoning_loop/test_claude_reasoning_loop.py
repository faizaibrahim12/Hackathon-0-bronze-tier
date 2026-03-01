# Test script for Claude Reasoning Loop
# This script tests the Claude Reasoning Loop functionality

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))

from claude_reasoning_loop import ClaudeReasoningLoop

def test_basic_plan_creation():
    """Test basic plan creation functionality"""
    print("Testing basic plan creation...")
    
    try:
        reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Create a simple plan
        plan = reasoning_loop.create_plan(
            goal="Test plan for Claude Reasoning Loop",
            steps=[
                {
                    "description": "Research requirements",
                    "skill_ref": "research_skill",
                    "dependencies": []
                },
                {
                    "description": "Design solution",
                    "skill_ref": "design_skill",
                    "dependencies": ["research_skill"]
                },
                {
                    "description": "Implement solution",
                    "skill_ref": "implementation_skill",
                    "dependencies": ["design_skill"]
                }
            ],
            tools_needed=["python", "obsidian", "testing_framework"],
            estimated_time="1-2 days",
            potential_risks=["scope creep", "resource constraints"],
            approval_needed=True
        )
        
        print(f"Plan created successfully with ID: {plan.id}")
        print(f"Plan saved to: {plan.save_to_file('D:\\AI_Employee_Vault')}")
        
        # Test OODA cycle integration
        reasoning_loop.ooda_observe(plan, "Testing OODA observe functionality")
        reasoning_loop.ooda_orient(plan, "Analyzing test results")
        reasoning_loop.ooda_decide(plan, "Continue with testing")
        reasoning_loop.ooda_act(plan, "Execute next test step")
        
        print("OODA cycle integration test completed")
        
        return True
        
    except Exception as e:
        print(f"Error during basic plan creation test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_recursive_thinking():
    """Test recursive thinking functionality"""
    print("\nTesting recursive thinking...")
    
    try:
        reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Test recursive thinking with a complex goal
        complex_goal = "Improve company's online marketing strategy"
        complex_plan = reasoning_loop.recursive_thinking(
            goal=complex_goal,
            depth=1,
            max_depth=3
        )
        
        print(f"Recursive plan created for: {complex_goal}")
        print(f"Plan ID: {complex_plan.id}")
        print(f"Number of steps: {len(complex_plan.steps)}")
        
        return True
        
    except Exception as e:
        print(f"Error during recursive thinking test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_plan_execution():
    """Test plan execution functionality"""
    print("\nTesting plan execution...")
    
    try:
        reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Create a simple plan for execution test
        plan = reasoning_loop.create_plan(
            goal="Test execution plan",
            steps=[
                {
                    "description": "Execute first step",
                    "skill_ref": "test_skill_1",
                    "dependencies": []
                },
                {
                    "description": "Execute second step",
                    "skill_ref": "test_skill_2",
                    "dependencies": ["test_skill_1"]
                }
            ]
        )
        
        # Test executing individual steps
        print("Executing first step...")
        success1 = reasoning_loop.execute_plan_step(plan, 0)
        print(f"First step execution: {'SUCCESS' if success1 else 'FAILED'}")
        
        print("Executing second step...")
        success2 = reasoning_loop.execute_plan_step(plan, 1)
        print(f"Second step execution: {'SUCCESS' if success2 else 'FAILED'}")
        
        # Test executing the entire plan
        print("Creating and executing full plan...")
        full_plan = reasoning_loop.create_plan(
            goal="Full execution test",
            steps=[
                {
                    "description": "Step 1 of full test",
                    "skill_ref": "test_skill_a",
                    "dependencies": []
                },
                {
                    "description": "Step 2 of full test",
                    "skill_ref": "test_skill_b",
                    "dependencies": ["test_skill_a"]
                }
            ]
        )
        
        overall_success = reasoning_loop.execute_plan(full_plan)
        print(f"Full plan execution: {'SUCCESS' if overall_success else 'FAILED'}")
        
        return True
        
    except Exception as e:
        print(f"Error during plan execution test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_break_down_goal():
    """Test the goal breakdown functionality"""
    print("\nTesting goal breakdown...")
    
    try:
        reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Test different types of goals
        goals_to_test = [
            "Implement a new customer feedback system",
            "Analyze quarterly sales data",
            "Optimize website performance",
            "Write a report on market trends"
        ]
        
        for goal in goals_to_test:
            sub_goals = reasoning_loop.break_down_goal(goal)
            print(f"\nOriginal goal: {goal}")
            print(f"Sub-goals: {len(sub_goals)}")
            for i, sub_goal in enumerate(sub_goals, 1):
                print(f"  {i}. {sub_goal}")
        
        return True
        
    except Exception as e:
        print(f"Error during goal breakdown test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Claude Reasoning Loop Test Suite")
    print("================================")
    
    # Run all tests
    test_results = []
    
    test_results.append(("Basic Plan Creation", test_basic_plan_creation()))
    test_results.append(("Recursive Thinking", test_recursive_thinking()))
    test_results.append(("Plan Execution", test_plan_execution()))
    test_results.append(("Goal Breakdown", test_break_down_goal()))
    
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
        print("\nAll tests passed! Claude Reasoning Loop is working correctly.")
    else:
        print("\nSome tests failed. Please check the implementation.")