"""
Get YOUR LinkedIn Profile URN
"""
import requests
import os
from dotenv import load_dotenv

load_dotenv()

access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not access_token:
    print("Token not found in .env!")
    exit()

headers = {
    "Authorization": f"Bearer {access_token}",
    "Linkedin-Version": "202601",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

# Get YOUR profile info
url = "https://api.linkedin.com/rest/me"

print("Fetching your profile info...")
resp = requests.get(url, headers=headers)

print(f"\nStatus: {resp.status_code}")

if resp.status_code == 200:
    data = resp.json()
    print("\n✓ Profile found!")
    print(f"  ID: {data.get('id', 'N/A')}")
    print(f"  URN: urn:li:person:{data.get('id', 'N/A')}")
    
    # Save to .env
    print("\n.env mein yeh add karo:")
    print(f"  LINKEDIN_PERSON_URN=urn:li:person:{data.get('id', 'N/A')}")
else:
    print(f"\n✗ Error: {resp.text[:200]}")
    print("\nToken mein read permissions nahi hain.")
    print("Naya token lo with 'r_basicprofile' scope")
