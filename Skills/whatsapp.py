# skills/whatsapp.py
# WhatsApp reply skill
import requests

class WhatsAppReplySkill:
    def __init__(self, mcp_server_url="MCP_SERVER_URL"):
        self.mcp_server_url = mcp_server_url
    
    def draft_reply(self, message):
        """Draft a reply based on message content"""
        msg_lower = message.lower()
        
        if any(kw in msg_lower for kw in ["hello", "hi", "hey"]):
            return "Hello! Thank you for your message. How can I help you today?"
        elif any(kw in msg_lower for kw in ["price", "quote", "cost"]):
            return "Thank you for your inquiry! I'd be happy to provide a quote. Could you please share more details about your requirements?"
        elif any(kw in msg_lower for kw in ["thank", "thanks"]):
            return "You're welcome! Feel free to reach out if you need anything else."
        else:
            return "Thank you for your message. Our team will get back to you shortly."

    def send_reply(self, sender, reply):
        """Send via MCP server"""
        try:
            requests.post(f"{self.mcp_server_url}/send", json={"to": sender, "message": reply})
            print(f"✅ Reply sent to {sender}")
        except Exception as e:
            print(f"❌ Failed to send: {e}")
