# whatsapp_watcher.py
# WhatsApp Business Cloud API (Meta) - No Twilio needed!
from flask import Flask, request, jsonify
import os
import requests
from dotenv import load_dotenv
import time
import hashlib
import hmac

load_dotenv()

app = Flask(__name__)

# WhatsApp Business Cloud API Credentials
WHATSAPP_BUSINESS_PHONE_ID = os.getenv("WHATSAPP_BUSINESS_PHONE_ID")
WHATSAPP_BUSINESS_TOKEN = os.getenv("WHATSAPP_BUSINESS_TOKEN")
WHATSAPP_BUSINESS_NUMBER = os.getenv("WHATSAPP_BUSINESS_NUMBER")
VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN", "my_verify_token_123")

# LinkedIn credentials
ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")
PERSON_URN = os.getenv("LINKEDIN_PERSON_URN", "urn:li:person:99woVmPA9t")

LINKEDIN_HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "X-Restli-Protocol-Version": "2.0.0",
    "Linkedin-Version": "202602",
    "Content-Type": "application/json"
}

WHATSAPP_API_URL = f"https://graph.facebook.com/v18.0/{WHATSAPP_BUSINESS_PHONE_ID}/messages"

def trigger_linkedin_post(message, from_number="Unknown"):
    """Create LinkedIn post from WhatsApp lead"""
    print("Triggering LinkedIn post from WhatsApp lead...")
    post_data = {
        "author": PERSON_URN,
        "commentary": f"New WhatsApp inquiry! Someone asked: '{message[:50]}...' Ready to help with web solutions. DM for details! #FaizaWebSolutions #WebDevelopment",
        "visibility": "PUBLIC",
        "distribution": {"feedDistribution": "MAIN_FEED"},
        "lifecycleState": "PUBLISHED"
    }
    post_resp = requests.post("https://api.linkedin.com/rest/posts", headers=LINKEDIN_HEADERS, json=post_data)
    if post_resp.status_code in (200, 201):
        post_id = post_resp.headers.get("x-restli-id")
        print(f"✅ LinkedIn post published! ID: {post_id}")
        return post_id
    else:
        print(f"❌ LinkedIn post failed: {post_resp.status_code} - {post_resp.text}")
        return None

def send_whatsapp_reply(to_number, message):
    """Send WhatsApp message via Meta Cloud API"""
    headers = {
        "Authorization": f"Bearer {WHATSAPP_BUSINESS_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": message}
    }
    resp = requests.post(WHATSAPP_API_URL, headers=headers, json=data)
    if resp.status_code == 200:
        print(f"✅ WhatsApp reply sent to {to_number}")
        return True
    else:
        print(f"❌ WhatsApp send failed: {resp.status_code} - {resp.text}")
        return False

@app.route("/webhook", methods=["GET"])
def verify_webhook():
    """Meta will verify this webhook"""
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    
    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("✅ Webhook verified by Meta!")
        return challenge, 200
    else:
        return "Forbidden", 403

@app.route("/webhook", methods=["POST"])
def whatsapp_webhook():
    """Receive WhatsApp messages"""
    data = request.get_json()
    
    # Log the full payload for debugging
    print(f"\n📱 WhatsApp Webhook Payload: {data}")
    
    # Check if this is a message notification
    try:
        entry = data["entry"][0]
        changes = entry["changes"][0]
        value = changes["value"]
        
        # Ignore status updates (delivered, read, etc.)
        if "messages" not in value:
            print("ℹ️ Status update, ignoring...")
            return jsonify({"status": "ok"}), 200
        
        message = value["messages"][0]
        from_number = message["from"]
        msg_type = message["type"]
        
        # Only handle text messages
        if msg_type == "text":
            incoming_msg = message["text"]["body"].strip()
            print(f"\n[{time.strftime('%Y-%m-%d %H:%M:%S')}] 📩 WhatsApp from {from_number}: {incoming_msg}")
            
            # Business-related filter
            keywords = ["quote", "price", "website", "project", "design", "hello", "hi", "help", "order", "buy", "service"]
            is_business_lead = any(kw in incoming_msg.lower() for kw in keywords)
            
            if is_business_lead:
                print("💼 Business lead detected! Triggering agent...")
                
                # Trigger LinkedIn post
                trigger_linkedin_post(incoming_msg, from_number)
                
                # Auto-reply
                send_whatsapp_reply(
                    from_number,
                    "Thanks for reaching out! Faiza Web Solutions team will reply soon with details. 🚀\n\nWe specialize in:\n• Website Development\n• Business Solutions\n• Custom Applications\n\nOur team will contact you within 24 hours!"
                )
            else:
                # General reply
                send_whatsapp_reply(
                    from_number,
                    "Hi! How can Faiza Web Solutions help you today? 😊\n\nFor business inquiries, please mention: quote, project, website, or design."
                )
        
        return jsonify({"status": "ok"}), 200
        
    except Exception as e:
        print(f"❌ Error processing webhook: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("📱 WhatsApp Business Watcher (Meta Cloud API)")
    print("=" * 60)
    print("\nSetup Instructions:")
    print("1. Go to: https://developers.facebook.com/apps/")
    print("2. Create a new app (Business type)")
    print("3. Add 'WhatsApp' product to your app")
    print("4. Get your Phone ID and Access Token from WhatsApp API settings")
    print("5. Set webhook URL in WhatsApp API settings:")
    print("   https://your-ngrok-url.ngrok.io/webhook")
    print("6. Verify token: " + VERIFY_TOKEN)
    print("\n7. Run ngrok: ngrok http 5000")
    print("8. Start this script")
    print("\n" + "=" * 60)
    print("Starting server on port 5000...")
    print("=" * 60 + "\n")
    app.run(port=5000, debug=True)
