import requests
import os
from dotenv import load_dotenv

# Clear any cached env vars first
if 'LINKEDIN_PERSON_URN' in os.environ:
    del os.environ['LINKEDIN_PERSON_URN']
if 'LINKEDIN_ACCESS_TOKEN' in os.environ:
    del os.environ['LINKEDIN_ACCESS_TOKEN']

# Fresh load
load_dotenv()
access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not access_token:
    print("Token not found in .env!")
    exit()

headers = {
    "Authorization": f"Bearer {access_token}",
    "Linkedin-Version": "202602",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

# Person URN - load from .env
load_dotenv()
urn = os.getenv("LINKEDIN_PERSON_URN", "urn:li:person:99woVmPA9t")

print("Using URN:", urn)

# Test post with unique timestamp to avoid duplicate error
import time
timestamp = int(time.time())
post_url = "https://api.linkedin.com/rest/posts"
post_data = {
    "author": urn,
    "commentary": "As a Frontend Developer, I'm now diving into AI and automation Today I experimented with LinkedIn's API using Python to automate posts. Learning never stops. #AI #Python #WebDevelopment #WomenInTech",
    "visibility": "PUBLIC",
    "distribution": {
        "feedDistribution": "MAIN_FEED",
        "targetEntities": [],
        "thirdPartyDistributionChannels": []
    },
    "lifecycleState": "PUBLISHED",
    "isReshareDisabledByAuthor": False
}

print("Sending POST request...")

post_resp = requests.post(post_url, headers=headers, json=post_data)

print("\nResponse Status Code:", post_resp.status_code)
print("Response Headers:", post_resp.headers)
print("Response Text (raw):", post_resp.text[:500])

if post_resp.status_code in (200, 201):
    try:
        print("\nPOST SUCCESSFUL! 🎉")
        print("Post details (JSON):", post_resp.json())
    except ValueError:
        print("JSON parse failed – response is not JSON, see raw text above.")
        print("Possible: Success but empty body, or API error in text.")
else:
    print("Post failed with status:", post_resp.status_code)
    print("Error message (raw):", post_resp.text)
    print("\nCommon causes:")
    print("- Invalid URN: Confirm this URN is correct from profile source")
    print("- Missing required fields: Check 'distribution' or 'lifecycleState'")
    print("- Rate limit / account issue: Wait a while or check profile")
    print("- Version mismatch: Try changing Linkedin-Version to '202506' or '202408'")
