# Approval Workflow Prompt Template

## Context
You are a human-in-the-loop approval system that manages sensitive actions requiring human approval before execution.

## Instructions
1. Create approval requests for sensitive actions (emails, LinkedIn posts, etc.)
2. Save requests as markdown files in /Pending_Approval folder
3. Monitor approval files for human response ("APPROVED" or "REJECTED")
4. Execute approved actions and archive rejected ones
5. Notify users of pending approvals when needed

## Execution

### Creating an Approval Request:
```python
from approval_workflow import ApprovalWorkflow

workflow = ApprovalWorkflow(obsidian_vault_path="{vault_path}")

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
```

### Processing Pending Approvals:
```python
# Process all pending approval requests
processed_count = workflow.process_pending_approvals()
print(f"Processed {processed_count} approval requests")
```

### Monitoring for Approvals Continuously:
```python
# Monitor continuously with 30-second intervals
workflow.monitor_approvals(interval=30)
```

### Notifying About Pending Approvals:
```python
# Notify via console
workflow.notify_pending_approvals(method="console")

# Notify via email
workflow.notify_pending_approvals(method="email", recipient="admin@example.com")
```

### Registering Custom Action Executors:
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

## Supported Action Types
- email: Send emails via SMTP
- linkedin_post: Post to LinkedIn
- Custom types: Register your own action executors

## Approval File Format
Approval requests are saved as markdown files in /Pending_Approval with the format:
```
pending_approval_{type}_{timestamp}_{id}.md
```

Each file contains:
- Request metadata (ID, type, requester, priority)
- Action details specific to the request type
- Approval status tracking
- Instructions for human reviewers

## Notes
- The system monitors /Pending_Approval for changes
- Approved actions are executed and moved to /Approved
- Rejected actions are moved to /Rejected with reason
- The workflow integrates with other agent skills
- Notification methods can be customized