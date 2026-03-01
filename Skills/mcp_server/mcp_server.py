import json
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import logging
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading
import socket
from typing import Dict, Any
import mimetypes

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join("D:\\AI_Employee_Vault\\Logs", "mcp_server.log")),
        logging.StreamHandler()
    ]
)

class EmailConfig:
    """Configuration for email sending"""
    def __init__(self):
        # Load from environment variables or config file
        self.smtp_server = os.getenv("EMAIL_SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("EMAIL_SMTP_PORT", "587"))
        self.sender_email = os.getenv("EMAIL_ADDRESS", "")
        self.sender_password = os.getenv("EMAIL_PASSWORD", "")  # Use app password for Gmail
        self.use_tls = os.getenv("EMAIL_USE_TLS", "true").lower() == "true"

class MCPServerHandler(BaseHTTPRequestHandler):
    """HTTP request handler for the MCP server"""
    
    def __init__(self, config: EmailConfig, *args, **kwargs):
        self.email_config = config
        super().__init__(*args, **kwargs)

    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        """Handle POST requests for MCP endpoints"""
        # Enable CORS
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        
        # Get the request body
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            # Parse the request
            request = json.loads(post_data.decode('utf-8'))
            
            # Route to appropriate handler
            if self.path == '/send_email':
                response = self.handle_send_email(request)
            elif self.path == '/health':
                response = self.handle_health_check()
            else:
                response = {
                    "error": f"Unknown endpoint: {self.path}",
                    "status": "error"
                }
            
            # Send response
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        except json.JSONDecodeError:
            error_response = {
                "error": "Invalid JSON in request",
                "status": "error"
            }
            self.wfile.write(json.dumps(error_response).encode('utf-8'))
        except Exception as e:
            error_response = {
                "error": f"Server error: {str(e)}",
                "status": "error"
            }
            self.wfile.write(json.dumps(error_response).encode('utf-8'))

    def do_GET(self):
        """Handle GET requests for health checks and discovery"""
        parsed_path = urlparse(self.path)
        path_parts = parsed_path.path.strip('/').split('/')
        
        # Enable CORS
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        
        if path_parts[0] == 'health':
            response = self.handle_health_check()
        elif path_parts[0] == 'capabilities':
            response = self.handle_capabilities()
        elif path_parts[0] == '':
            response = self.handle_root()
        else:
            response = {
                "error": f"Unknown endpoint: {self.path}",
                "status": "error"
            }
        
        self.wfile.write(json.dumps(response).encode('utf-8'))

    def handle_send_email(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Handle the send_email request"""
        try:
            # Extract email parameters from request
            recipient = request.get('recipient')
            subject = request.get('subject', '')
            body = request.get('body', '')
            cc = request.get('cc', [])
            bcc = request.get('bcc', [])
            attachments = request.get('attachments', [])
            
            if not recipient:
                return {
                    "error": "Recipient email address is required",
                    "status": "error"
                }
            
            # Validate email configuration
            if not self.email_config.sender_email or not self.email_config.sender_password:
                return {
                    "error": "Email configuration not set. Please configure EMAIL_ADDRESS and EMAIL_PASSWORD environment variables.",
                    "status": "error"
                }
            
            # Send the email
            success = self.send_email(
                recipient=recipient,
                subject=subject,
                body=body,
                cc=cc,
                bcc=bcc,
                attachments=attachments
            )
            
            if success:
                # Log the activity
                log_entry = {
                    "timestamp": datetime.now().isoformat(),
                    "action": "send_email",
                    "recipient": recipient,
                    "subject": subject,
                    "status": "success"
                }
                self.log_activity(log_entry)
                
                return {
                    "message": f"Email sent successfully to {recipient}",
                    "status": "success",
                    "recipient": recipient
                }
            else:
                return {
                    "error": f"Failed to send email to {recipient}",
                    "status": "error"
                }
                
        except Exception as e:
            logging.error(f"Error in handle_send_email: {str(e)}")
            return {
                "error": f"Error sending email: {str(e)}",
                "status": "error"
            }

    def handle_health_check(self) -> Dict[str, Any]:
        """Handle health check request"""
        return {
            "status": "healthy",
            "service": "MCP Email Server",
            "timestamp": datetime.now().isoformat()
        }

    def handle_capabilities(self) -> Dict[str, Any]:
        """Return server capabilities"""
        return {
            "capabilities": [
                {
                    "name": "send_email",
                    "description": "Send an email with optional attachments",
                    "parameters": {
                        "recipient": "Email address of recipient",
                        "subject": "Subject of the email",
                        "body": "Body content of the email",
                        "cc": "List of CC recipients (optional)",
                        "bcc": "List of BCC recipients (optional)",
                        "attachments": "List of attachment file paths (optional)"
                    }
                }
            ],
            "status": "active"
        }

    def handle_root(self) -> Dict[str, Any]:
        """Handle root endpoint"""
        return {
            "service": "MCP Email Server",
            "version": "1.0.0",
            "description": "Model Context Protocol server for email sending",
            "endpoints": [
                "/send_email (POST) - Send an email",
                "/health (GET) - Health check",
                "/capabilities (GET) - Available capabilities"
            ],
            "status": "running"
        }

    def send_email(self, recipient: str, subject: str, body: str, cc: list = None, bcc: list = None, attachments: list = None) -> bool:
        """Send an email using SMTP"""
        try:
            # Create message
            message = MIMEMultipart()
            message["From"] = self.email_config.sender_email
            message["To"] = recipient
            message["Subject"] = subject
            
            if cc:
                message["Cc"] = ", ".join(cc)
            
            # Add body to email
            message.attach(MIMEText(body, "plain"))
            
            # Add attachments if any
            if attachments:
                for file_path in attachments:
                    if os.path.isfile(file_path):
                        with open(file_path, "rb") as attachment:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(attachment.read())
                        
                        encoders.encode_base64(part)
                        part.add_header(
                            'Content-Disposition',
                            f'attachment; filename= {os.path.basename(file_path)}'
                        )
                        message.attach(part)
            
            # Create recipients list
            all_recipients = [recipient]
            if cc:
                all_recipients.extend(cc)
            if bcc:
                all_recipients.extend(bcc)
            
            # Create SMTP session
            context = ssl.create_default_context()
            with smtplib.SMTP(self.email_config.smtp_server, self.email_config.smtp_port) as server:
                server.starttls(context=context)  # Enable encryption
                server.login(self.email_config.sender_email, self.email_config.sender_password)
                text = message.as_string()
                server.sendmail(self.email_config.sender_email, all_recipients, text)
            
            logging.info(f"Email sent successfully to {recipient}")
            return True
            
        except Exception as e:
            logging.error(f"Failed to send email: {str(e)}")
            return False

    def log_activity(self, log_entry: Dict[str, Any]):
        """Log activity to the vault"""
        try:
            logs_dir = os.path.join("D:\\AI_Employee_Vault\\Logs")
            os.makedirs(logs_dir, exist_ok=True)
            
            log_file = os.path.join(logs_dir, f"email_activities_{datetime.now().strftime('%Y%m%d')}.log")
            
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
                
        except Exception as e:
            logging.error(f"Failed to log activity: {str(e)}")


class MCPServer:
    """Main MCP Server class"""
    
    def __init__(self, host: str = "localhost", port: int = 8000):
        self.host = host
        self.port = port
        self.server = None
        self.email_config = EmailConfig()
        self.is_running = False
        
    def start(self):
        """Start the MCP server"""
        # Create a partial function with the config
        def handler_with_config(*args, **kwargs):
            return MCPServerHandler(self.email_config, *args, **kwargs)
        
        try:
            self.server = HTTPServer((self.host, self.port), handler_with_config)
            self.is_running = True
            
            logging.info(f"MCP Server starting on {self.host}:{self.port}")
            print(f"MCP Server starting on {self.host}:{self.port}")
            
            # Log server startup
            startup_log = {
                "timestamp": datetime.now().isoformat(),
                "action": "server_start",
                "host": self.host,
                "port": self.port,
                "status": "started"
            }
            self.log_activity(startup_log)
            
            self.server.serve_forever()
            
        except KeyboardInterrupt:
            logging.info("MCP Server shutting down...")
            print("\nMCP Server shutting down...")
            self.stop()
        except Exception as e:
            logging.error(f"Error starting MCP Server: {str(e)}")
            raise

    def stop(self):
        """Stop the MCP server"""
        if self.server:
            self.server.shutdown()
            self.is_running = False
            
            # Log server shutdown
            shutdown_log = {
                "timestamp": datetime.now().isoformat(),
                "action": "server_stop",
                "status": "stopped"
            }
            self.log_activity(shutdown_log)
            
            logging.info("MCP Server stopped")
            print("MCP Server stopped")

    def log_activity(self, log_entry: Dict[str, Any]):
        """Log activity to the vault"""
        try:
            logs_dir = os.path.join("D:\\AI_Employee_Vault\\Logs")
            os.makedirs(logs_dir, exist_ok=True)
            
            log_file = os.path.join(logs_dir, f"mcp_server_activities_{datetime.now().strftime('%Y%m%d')}.log")
            
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
                
        except Exception as e:
            logging.error(f"Failed to log activity: {str(e)}")

    def run_in_thread(self):
        """Run the server in a separate thread"""
        server_thread = threading.Thread(target=self.start)
        server_thread.daemon = True
        server_thread.start()
        return server_thread

def find_free_port(start_port=8000):
    """Find a free port starting from start_port"""
    for port in range(start_port, start_port + 100):  # Check next 100 ports
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(('localhost', port))
                return port
            except OSError:
                continue
    raise RuntimeError("No free ports available")

def main():
    """Main function to run the MCP server"""
    logging.info("Initializing MCP Server...")
    
    # Find a free port
    try:
        port = find_free_port(8000)
        print(f"Found available port: {port}")
    except RuntimeError as e:
        print(f"Error: {e}")
        return
    
    # Create and start the server
    server = MCPServer(host="localhost", port=port)
    
    print(f"MCP Server will start on localhost:{port}")
    print("Press Ctrl+C to stop the server")
    print("\nMake sure to set the following environment variables:")
    print("- EMAIL_ADDRESS: Your email address")
    print("- EMAIL_PASSWORD: Your email password or app password")
    print("- EMAIL_SMTP_SERVER: SMTP server (default: smtp.gmail.com)")
    print("- EMAIL_SMTP_PORT: SMTP port (default: 587)")
    print("- EMAIL_USE_TLS: Whether to use TLS (default: true)")
    
    try:
        server.start()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        server.stop()

if __name__ == "__main__":
    main()