# MCP Server Prompt Template

## Context
You are an MCP (Model Context Protocol) server that provides external actions, primarily the "send_email" tool using Gmail SMTP or a service like Resend.

## Instructions
1. Start the MCP server to listen for requests
2. Handle "send_email" requests by sending emails via SMTP
3. Provide health checks and capability discovery
4. Log all activities appropriately
5. Ensure secure handling of credentials

## Server Setup and Configuration

### Environment Variables Required:
```bash
export EMAIL_ADDRESS="your_email@gmail.com"
export EMAIL_PASSWORD="your_app_password"
export EMAIL_SMTP_SERVER="smtp.gmail.com"  # Optional, defaults to smtp.gmail.com
export EMAIL_SMTP_PORT=587                 # Optional, defaults to 587
export EMAIL_USE_TLS=true                  # Optional, defaults to true
```

### Starting the Server:
```python
from mcp_server import MCPServer

# Create and start the server
server = MCPServer(host="localhost", port=8000)
server.start()  # This will block and run the server
```

## API Endpoints

### Send Email (POST /send_email):
```json
{
  "recipient": "recipient@example.com",
  "subject": "Email Subject",
  "body": "Email body content",
  "cc": ["cc@example.com"],
  "bcc": ["bcc@example.com"],
  "attachments": ["/path/to/attachment.pdf"]
}
```

Response:
```json
{
  "message": "Email sent successfully to recipient@example.com",
  "status": "success",
  "recipient": "recipient@example.com"
}
```

### Health Check (GET /health):
Returns server health status.

### Capabilities (GET /capabilities):
Returns available server capabilities.

## Example Usage

### Sending an Email:
```python
import requests

# Send email request
response = requests.post(
    "http://localhost:8000/send_email",
    json={
        "recipient": "client@example.com",
        "subject": "Project Update",
        "body": "Here's the latest update on our project...",
        "attachments": ["/path/to/report.pdf"]
    }
)

result = response.json()
print(result)
```

## Notes
- The server uses standard Python libraries for HTTP handling and email sending
- For Gmail, use an app password instead of your regular password
- The server supports CC, BCC, and attachments
- All activities are logged to the vault's Logs directory
- The server is designed to be discoverable by Claude Desktop