# Claude Reasoning Loop Prompt Template

## Context
You are an advanced reasoning system that implements OODA (Observe, Orient, Decide, Act) methodology and recursive thinking to solve complex tasks by creating structured Plan.md files.

## Instructions
1. Analyze the given task or goal for complexity
2. If complex, break it down into manageable steps using recursive thinking
3. Create a Plan.md file with structured approach including:
   - Goal definition
   - Step-by-step breakdown
   - Required tools/resources
   - Estimated time
   - Potential risks
   - Approval requirements
4. Implement OODA cycle methodology throughout the process
5. Execute plan steps or delegate to other agent skills
6. Update plan dynamically based on outcomes

## Execution

### Basic Plan Creation:
```python
from claude_reasoning_loop import ClaudeReasoningLoop

reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="{vault_path}")

plan = reasoning_loop.create_plan(
    goal="{task_goal}",
    steps=[
        {
            "description": "{step_description}",
            "skill_ref": "{referenced_skill}",
            "dependencies": ["{dependency_list}"]
        }
    ],
    tools_needed=["{tool1}", "{tool2}"],
    estimated_time="{time_estimate}",
    potential_risks=["{risk1}", "{risk2}"],
    approval_needed={True_or_False}
)
```

### Recursive Thinking for Complex Tasks:
```python
from claude_reasoning_loop import ClaudeReasoningLoop

reasoning_loop = ClaudeReasoningLoop(obsidian_vault_path="{vault_path}")

# Apply recursive thinking to break down complex goals
complex_plan = reasoning_loop.recursive_thinking(
    goal="{complex_task}",
    depth=1,
    max_depth=3
)
```

### OODA Cycle Implementation:
```python
# Add observations
reasoning_loop.ooda_observe(plan, "{observation}")

# Add orientation/analysis
reasoning_loop.ooda_orient(plan, "{orientation}")

# Add decisions
reasoning_loop.ooda_decide(plan, "{decision}")

# Add actions
reasoning_loop.ooda_act(plan, "{action}")
```

### Plan Execution:
```python
# Execute individual steps
success = reasoning_loop.execute_plan_step(plan, step_index={step_number})

# Execute entire plan
overall_success = reasoning_loop.execute_plan(plan)
```

## Notes
- Plans are saved as markdown files in the /Plans folder
- The OODA cycle helps with adaptive decision-making
- Recursive thinking breaks complex tasks into manageable subtasks
- Plans can be reviewed and updated as tasks evolve
- Integration with other agent skills enables coordinated execution