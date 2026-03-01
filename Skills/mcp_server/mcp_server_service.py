# MCP Server Service
# Runs the MCP server as a service with proper configuration

import os
import sys
import time
import logging
from datetime import datetime
from threading import Thread

# Add the current directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__)))

from mcp_server import MCPServer, find_free_port

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "mcp_server_service.log")),
        logging.StreamHandler()
    ]
)

def check_environment_variables():
    """Check if required environment variables are set"""
    required_vars = ["EMAIL_ADDRESS", "EMAIL_PASSWORD"]
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"WARNING: Missing required environment variables: {', '.join(missing_vars)}")
        print("Please set them before starting the server:")
        print("  set EMAIL_ADDRESS=your_email@gmail.com")
        print("  set EMAIL_PASSWORD=your_app_password")
        print("")
        return False
    
    return True

def start_server():
    """Start the MCP server"""
    logging.info("Starting MCP Server Service...")
    print("Starting MCP Server Service...")
    
    # Check environment variables
    if not check_environment_variables():
        print("Environment variables not set. Server will start but email sending will fail.")
        print("Press Enter to continue anyway, or Ctrl+C to quit.")
        try:
            input()
        except KeyboardInterrupt:
            print("\nExiting...")
            return
    
    # Find a free port
    try:
        port = find_free_port(8000)
        print(f"Found available port: {port}")
        logging.info(f"Found available port: {port}")
    except RuntimeError as e:
        logging.error(f"Error finding free port: {e}")
        print(f"Error: {e}")
        return
    
    # Create and start the server
    server = MCPServer(host="localhost", port=port)
    
    print(f"MCP Server starting on localhost:{port}")
    print("Server capabilities:")
    print("  - send_email: Send emails via SMTP")
    print("  - health check: Check server status")
    print("  - discovery: View available capabilities")
    print("")
    print("Press Ctrl+C to stop the server")
    print("")
    
    try:
        server.start()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        logging.info("Received interrupt signal, shutting down server...")
        server.stop()
        print("Server stopped.")
    except Exception as e:
        logging.error(f"Unexpected error in server: {str(e)}")
        print(f"Error: {str(e)}")

def main():
    """Main function to run the MCP Server service"""
    print("MCP Server Service")
    print("==================")
    
    # Display current environment variables (partially masked for security)
    email_addr = os.getenv("EMAIL_ADDRESS", "")
    if email_addr:
        masked_email = email_addr.split('@')[0][:3] + '...' + email_addr.split('@')[1] if len(email_addr.split('@')[0]) > 3 else email_addr
        print(f"Configured email: {masked_email}")
    else:
        print("Email not configured (set EMAIL_ADDRESS environment variable)")
    
    print("")
    
    # Start the server
    start_server()

if __name__ == "__main__":
    main()