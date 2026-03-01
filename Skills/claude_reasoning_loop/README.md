# Claude Reasoning Loop Agent Skill

## Overview
Implements an OODA-style (Observe, Orient, Decide, Act) or recursive thinking system that creates and updates Plan.md files for complex tasks before taking action.

## Prerequisites
1. Python 3.x
2. Access to your Obsidian vault
3. Understanding of the OODA loop methodology

## Features
- **OODA Loop Implementation**: Observe, Orient, Decide, Act methodology for adaptive decision-making
- **Recursive Thinking**: Breaks down complex tasks into manageable subtasks
- **Plan Generation**: Creates structured Plan.md files with goals, steps, tools, risks, and approvals
- **Dynamic Updates**: Adjusts plans based on outcomes and new information
- **Integration**: Works with other agent skills in your vault ecosystem

## Installation
No special dependencies required. Simply copy the files to your Skills directory.

## Usage

### Basic Plan Creation
```python
from claude_reasoning_loop import ClaudeReasoningLoop

# Initialize the reasoning loop
reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="D:\\AI_Employee_Vault")

# Create a plan for a specific goal
plan = reasoning_loop.create_plan(
    goal="Implement a new customer feedback system",
    steps=[
        {
            "description": "Research existing feedback systems",
            "skill_ref": "research_skill",
            "dependencies": []
        },
        {
            "description": "Design feedback collection interface",
            "skill_ref": "design_skill",
            "dependencies": ["research_skill"]
        }
    ],
    tools_needed=["survey_tool", "analytics_platform"],
    estimated_time="2-3 weeks",
    potential_risks=["low response rate", "technical limitations"],
    approval_needed=True
)
```

### Recursive Thinking for Complex Tasks
```python
# Apply recursive thinking to break down complex goals
complex_plan = reasoning_loop.recursive_thinking(
    goal="Transform customer service operations",
    depth=1,
    max_depth=3
)
```

### OODA Cycle Integration
```python
# Add observations about the current situation
reasoning_loop.ooda_observe(plan, "Customer satisfaction scores declining")

# Analyze the situation
reasoning_loop.ooda_orient(plan, "Root cause appears to be slow response times")

# Make decisions based on analysis
reasoning_loop.ooda_decide(plan, "Implement live chat support system")

# Execute the decided action
reasoning_loop.ooda_act(plan, "Deploy live chat widget on website")
```

### Plan Execution
```python
# Execute individual steps
success = reasoning_loop.execute_plan_step(plan, step_index=0)

# Execute the entire plan
overall_success = reasoning_loop.execute_plan(plan)
```

## Plan File Structure
The system creates Plan.md files in the `/Plans` folder with the following structure:

```markdown
# Plan: [Goal Title]

**ID:** [Unique Identifier]
**Created:** [Timestamp]
**Last Updated:** [Timestamp]
**Status:** [Planning/In Progress/Completed/Failed]

## Goal
[Detailed goal description]

## Steps
1. **[Step Description]**
   - Status: [pending/in_progress/completed/failed]
   - Skill: [Referenced skill if applicable]
   - Dependencies: [List of dependencies]
   - Result: [Outcome of execution]
   - Executed: [Execution timestamp]

## Tools Needed
- [List of required tools]

## Estimated Time
[Time estimate]

## Potential Risks
- [List of potential risks]

## Approval Needed
[Yes/No]

## Outcomes
- [Success/Failure]: [Description] ([Timestamp])

## OODA Cycle
### Observe
- [Observations]

### Orient
- [Analysis/Orientation]

### Decide
- [Decisions made]

### Act
- [Actions taken]
```

## How It Works
1. **Task Analysis**: The system analyzes the complexity of the given task
2. **Plan Generation**: Creates a structured Plan.md file with all necessary components
3. **OODA Integration**: Applies the OODA loop methodology throughout the process
4. **Execution**: Executes plan steps, either individually or as a whole
5. **Adaptive Updates**: Modifies the plan based on outcomes and new information
6. **Documentation**: Maintains detailed records of the planning and execution process

## Integration with Other Skills
The Claude Reasoning Loop can coordinate with other agent skills in your vault:
- References other skills in plan steps
- Triggers other skills during execution
- Incorporates outputs from other skills into planning
- Enables coordinated multi-skill workflows

## Best Practices
- Use descriptive goal statements for clearer plans
- Identify dependencies between steps to ensure proper sequencing
- Regularly update plans as new information becomes available
- Leverage the OODA cycle for adaptive decision-making
- Use recursive thinking for complex, multi-faceted problems

## Troubleshooting
- If plans aren't saving, check that the /Plans directory exists in your vault
- Verify that the vault path is correctly specified
- Ensure sufficient permissions to write files in the vault directory