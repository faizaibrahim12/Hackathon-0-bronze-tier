# Human-in-the-Loop Approval Workflow Agent Skill

## Overview
Implements a human approval workflow for sensitive actions (LinkedIn posts, emails, etc.) by creating approval requests in /Approvals folder and waiting for human response.

## Prerequisites
1. Python 3.x
2. Access to your Obsidian vault with /Pending_Approval, /Approved, and /Rejected directories

## Features
- **Approval Requests**: Creates structured approval requests as markdown files
- **Status Tracking**: Monitors approval status (PENDING, APPROVED, REJECTED)
- **Action Execution**: Executes approved actions and archives rejected ones
- **Notification System**: Alerts users to pending approvals
- **Flexible Actions**: Supports multiple action types with custom executors
- **Audit Trail**: Maintains records of all approval decisions

## Installation
No special dependencies required. The workflow uses only built-in Python libraries.

## Usage

### Basic Usage
```python
from approval_workflow import ApprovalWorkflow

# Initialize the workflow
workflow = ApprovalWorkflow(obsidian_vault_path="D:\\AI_Employee_Vault")

# Create an approval request for sending an email
request_file = workflow.create_approval_request(
    request_type="email",
    action_details={
        "recipient": "client@example.com",
        "subject": "Project Proposal",
        "body": "Dear client, please find attached our project proposal..."
    },
    requester="Email Automation System",
    priority="high"
)

# Process all pending approval requests
processed_count = workflow.process_pending_approvals()
print(f"Processed {processed_count} approval requests")
```

### Continuous Monitoring
```python
# Monitor for approvals continuously (checks every 30 seconds)
workflow.monitor_approvals(interval=30)
```

### Notification System
```python
# Notify about pending approvals via console
workflow.notify_pending_approvals(method="console")

# Notify via email (requires MCP server setup)
workflow.notify_pending_approvals(method="email", recipient="admin@example.com")
```

### Custom Action Executors
```python
def custom_action_executor(action_details):
    # Implement custom action execution logic
    print(f"Executing custom action: {action_details}")
    return True  # Return True for success, False for failure

# Register the custom executor
workflow.register_executor("custom_action", custom_action_executor)

# Now you can create approval requests for custom actions
workflow.create_approval_request(
    request_type="custom_action",
    action_details={"param1": "value1", "param2": "value2"}
)
```

## Approval Process

### 1. Request Creation
The system creates markdown files in `/Pending_Approval` with the naming convention:
```
pending_approval_{type}_{timestamp}_{id}.md
```

### 2. Human Review
Users review the generated files and update the status:
- Change "PENDING" to "APPROVED" to approve
- Change "PENDING" to "REJECTED" to reject and provide a reason

### 3. Automatic Processing
The system detects changes and:
- Executes approved actions and moves files to `/Approved`
- Archives rejected actions to `/Rejected` with the reason

## Supported Action Types

### Email Actions
Handles email sending requests with:
- Recipient address
- Subject and body
- Priority level

### LinkedIn Post Actions
Handles LinkedIn posting requests with:
- Post content
- Target audience
- Scheduling information

### Custom Actions
Register your own action types with custom executors.

## File Structure
The approval workflow uses these vault directories:
- `/Pending_Approval` - Contains pending approval requests
- `/Approved` - Contains approved and executed requests
- `/Rejected` - Contains rejected requests with reasons

## Integration with Other Skills
The approval workflow integrates seamlessly with:
- MCP Server for email notifications
- LinkedIn Poster for social media approvals
- Claude Reasoning Loop for complex task approvals
- Other agent skills requiring human oversight

## Security Considerations
- Approval files contain sensitive action details
- Access to vault directories should be restricted
- Audit trails maintain records of all decisions
- Action executors should validate inputs before execution

## Troubleshooting
- If approval files aren't being processed, check that the monitoring function is running
- Verify that the vault directory paths are correct
- Ensure that action executors are properly registered
- Check file permissions for the vault directories

## Example Workflow

1. An agent skill requests approval for sending an email
2. The approval workflow creates a file in `/Pending_Approval`
3. The user reviews and approves the request by editing the file
4. The workflow detects the approval and executes the email sending
5. The processed file is moved to `/Approved` with execution details