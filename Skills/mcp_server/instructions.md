# MCP Server Agent Skill

## Purpose
Implements an MCP (Model Context Protocol) server that provides external actions, primarily the "send_email" tool using Gmail SMTP or a service like Resend.

## Functionality
- Runs as a local HTTP server to handle MCP requests
- Provides "send_email" capability using Gmail SMTP or alternative service
- Makes the server discoverable by Claude Desktop
- Handles authentication and secure transmission of emails
- Logs all email sending activities

## Input Parameters
- Email recipient address
- Email subject
- Email body content
- (Optional) Attachments
- Authentication credentials (securely stored/configured)

## Output
- Confirmation of email sent status
- Error messages if sending fails
- Activity logs in the vault

## Dependencies
- Python HTTP server libraries
- Email sending libraries (smtplib, email)
- Configuration for email service (Gmail SMTP or Resend)
- MCP protocol compliance