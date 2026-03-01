# whatsapp_twilio_watcher.py
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import os
from dotenv import load_dotenv
import requests
import logging

load_dotenv()

app = Flask(__name__)

logging.basicConfig(filename='whatsapp.log', level=logging.INFO)

# LinkedIn setup
LINKEDIN_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")
PERSON_URN = "urn:li:person:99woVmPA9t"  # tumhara URN

HEADERS = {
    "Authorization": f"Bearer {LINKEDIN_TOKEN}",
    "Linkedin-Version": "202602",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

KEYWORDS = ["quote", "price", "website", "project", "design", "web", "hello", "hi", "help", "service"]

def trigger_linkedin_post(message):
    try:
        commentary = f"New WhatsApp inquiry! User said: '{message[:80]}...' Ready to help with web solutions. DM me! #FaizaWebSolutions"
        payload = {
            "author": PERSON_URN,
            "commentary": commentary,
            "visibility": "PUBLIC",
            "distribution": {"feedDistribution": "MAIN_FEED"},
            "lifecycleState": "PUBLISHED"
        }
        resp = requests.post("https://api.linkedin.com/rest/posts", headers=HEADERS, json=payload)
        if resp.status_code in (200, 201):
            logging.info("LinkedIn post triggered from WhatsApp")
            return True
        logging.error(f"LinkedIn post fail: {resp.text}")
        return False
    except Exception as e:
        logging.error(f"LinkedIn error: {e}")
        return False

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    incoming_msg = request.values.get("Body", "").strip().lower()
    from_number = request.values.get("From", "Unknown")

    log = f"WhatsApp from {from_number}: {incoming_msg}"
    print(log)
    logging.info(log)

    resp = MessagingResponse()

    if any(kw in incoming_msg for kw in KEYWORDS):
        print("Lead detected!")
        if trigger_linkedin_post(incoming_msg):
            resp.message("Thanks! We've shared a related post on LinkedIn. Team will reply soon. 🚀")
        else:
            resp.message("Thanks! Team will get back soon.")
    else:
        resp.message("Hi! How can Faiza Web Solutions help you? 😊")

    return str(resp)

if __name__ == "__main__":
    print("WhatsApp Twilio Watcher running...")
    print("Run 'ngrok http 5000' in another terminal")
    print("Paste ngrok URL in Twilio sandbox webhook")
    app.run(port=5000, debug=False)
