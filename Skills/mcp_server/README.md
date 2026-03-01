# MCP Server Agent Skill

## Overview
Implements an MCP (Model Context Protocol) server that provides external actions, primarily the "send_email" tool using Gmail SMTP or a service like Resend.

## Prerequisites
1. Python 3.x
2. Email account with SMTP access (Gmail, Outlook, etc.)
3. Network access to run a local server

## Features
- **MCP Compliance**: Follows Model Context Protocol standards
- **Email Sending**: Send emails with subject, body, attachments, CC, and BCC
- **RESTful API**: HTTP-based endpoints for easy integration
- **Health Checks**: Built-in health check and capability discovery
- **Activity Logging**: Logs all email sending activities to your vault
- **Secure Transmission**: Uses TLS encryption for email transmission

## Installation
No special dependencies required. The server uses only built-in Python libraries.

## Configuration

### Environment Variables
Before starting the server, set the following environment variables:

```bash
# Required
export EMAIL_ADDRESS="your_email@gmail.com"
export EMAIL_PASSWORD="your_app_password"

# Optional (defaults shown)
export EMAIL_SMTP_SERVER="smtp.gmail.com"
export EMAIL_SMTP_PORT=587
export EMAIL_USE_TLS=true
```

### For Gmail Users
- Use an App Password instead of your regular password
- To create an App Password: Google Account > Security > App passwords
- Select "Mail" and your device to generate the password

## Usage

### Starting the Server
```bash
# Set environment variables first
export EMAIL_ADDRESS="your_email@gmail.com"
export EMAIL_PASSWORD="your_app_password"

# Run the server
python mcp_server.py
```

The server will automatically find an available port starting from 8000.

### API Endpoints

#### Send Email (POST /send_email)
Send an email with optional attachments, CC, and BCC.

**Request Body:**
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

**Example Request:**
```bash
curl -X POST http://localhost:8000/send_email \
  -H "Content-Type: application/json" \
  -d '{
    "recipient": "client@example.com",
    "subject": "Project Update",
    "body": "Here is the latest update on our project...",
    "attachments": ["C:/path/to/report.pdf"]
  }'
```

**Response:**
```json
{
  "message": "Email sent successfully to client@example.com",
  "status": "success",
  "recipient": "client@example.com"
}
```

#### Health Check (GET /health)
Check if the server is running.

```bash
curl http://localhost:8000/health
```

#### Capabilities (GET /capabilities)
Discover available server capabilities.

```bash
curl http://localhost:8000/capabilities
```

#### Root Endpoint (GET /)
Get server information.

```bash
curl http://localhost:8000/
```

## Integration with Claude Desktop

The MCP server is designed to be discoverable by Claude Desktop. To integrate:

1. Start the MCP server
2. Configure Claude Desktop to connect to the server at http://localhost:PORT
3. Claude will automatically discover the available capabilities

## Security Considerations

- Store email credentials securely using environment variables
- For Gmail, always use App Passwords instead of your regular password
- The server runs locally on your machine
- All communications use TLS encryption for email transmission
- Activity logs are stored in your vault's Logs directory

## Logging
All server activities are logged to files in the `/Logs` directory of your vault:
- `mcp_server_activities_YYYYMMDD.log` - Server start/stop events
- `email_activities_YYYYMMDD.log` - Email sending activities

## Troubleshooting

### Common Issues:
1. **Authentication Failed**: Check your email address and password/app password
2. **Connection Timeout**: Verify your internet connection and firewall settings
3. **Port Already in Use**: The server will automatically find an available port
4. **Attachment Issues**: Ensure attachment file paths are accessible

### For Gmail Users:
- Make sure 2-factor authentication is enabled
- Generate an App Password specifically for this application
- Check that your account allows "Less secure app access" if not using App Passwords

## Example Use Cases

### Automated Reporting
Set up automated reports to be emailed to stakeholders:
```python
# In your automation script
requests.post("http://localhost:8000/send_email", json={
    "recipient": "team@example.com",
    "subject": "Daily Report - " + datetime.now().strftime("%Y-%m-%d"),
    "body": generate_daily_report(),
    "attachments": ["/path/to/generated/report.pdf"]
})
```

### Notification System
Integrate with your other agent skills to send notifications:
```python
# From another agent skill
def send_notification(recipient, subject, message):
    requests.post("http://localhost:8000/send_email", json={
        "recipient": recipient,
        "subject": subject,
        "body": message
    })
```

## Stopping the Server
Press `Ctrl+C` in the terminal where the server is running to shut it down gracefully.