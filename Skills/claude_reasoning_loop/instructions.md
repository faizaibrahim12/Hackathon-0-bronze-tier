# Claude Reasoning Loop Agent Skill

## Purpose
Implements an OODA-style (Observe, Orient, Decide, Act) or recursive thinking system that creates and updates Plan.md files for complex tasks before taking action.

## Functionality
- Analyzes complex tasks and breaks them into manageable steps
- Creates Plan.md files with structured approach
- Implements OODA loop methodology (Observe, Orient, Decide, Act)
- Updates plans dynamically based on outcomes and new information
- Integrates with existing vault structure and other agent skills

## Input Parameters
- Task description or objective
- Available tools and resources
- Constraints and requirements
- Success criteria

## Output
- Creates Plan.md files in /Plans folder with format: YYYYMMDD_TaskName_Plan.md
- Each plan includes: Goal, Steps, Tools Needed, Estimated Time, Potential Risks, Approval Needed
- Executes plan steps or delegates to other agent skills
- Updates plan with outcomes and adjusts as needed

## Dependencies
- Natural language processing capabilities
- Integration with vault file system
- Access to other agent skills
- Recursive thinking implementation