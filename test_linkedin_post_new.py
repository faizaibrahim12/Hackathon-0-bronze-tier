import requests
import os
from dotenv import load_dotenv

load_dotenv()
access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not access_token:
    print("Token .env mein nahi mila! Check karo.")
    exit()

# Headers (important changes: Linkedin-Version add karo, latest version use karo)
headers = {
    "Authorization": f"Bearer {access_token}",
    "X-Restli-Protocol-Version": "2.0.0",
    "Linkedin-Version": "202602",  # Current as of Feb 2026 – agar future mein change ho to docs se update karo
    "Content-Type": "application/json"
}

# Step 1: Person ID / URN lo (author ke liye zaroori)
userinfo_url = "https://api.linkedin.com/v2/userinfo"  # Better than /me for openid scopes
me_response = requests.get(userinfo_url, headers=headers)

if me_response.status_code != 200:
    print("Error getting user info / URN:", me_response.status_code, me_response.text)
    print("Common fixes: Add 'openid profile' scopes if not already, regenerate token with them.")
    exit()

user_data = me_response.json()
person_id = user_data.get("sub")  # 'sub' is the person ID in openid
if not person_id:
    print("No 'sub' in response:", user_data)
    exit()

urn = f"urn:li:person:{person_id}"
print("Your Person URN (save this for future use):", urn)

# Step 2: Test post bhejo (Posts API endpoint)
post_url = "https://api.linkedin.com/rest/posts"

post_data = {
    "author": urn,
    "commentary": "Silver Tier Completed ✅\n\nPersonal AI Employee Hackathon 0: Building Autonomous FTEs (Full-Time Equivalent) in 2026\n\nEstimated Time: 20–30 Hours\n\n✔ Built multiple Watcher scripts (Gmail, WhatsApp, LinkedIn)\n✔ Automated LinkedIn posting system for business sales generation\n✔ Implemented Claude reasoning loop that dynamically generates Plan.md\n✔ Developed a working MCP server for external actions (e.g., sending emails)\n✔ Designed Human-in-the-loop approval workflow for sensitive operations\n✔ Configured basic task scheduling via cron\n✔ Implemented all AI functionality as structured Agent Skills\n\nFrom planning systems to building autonomous workflows.\n\nThis is not just automation.\nThis is the foundation of autonomous digital employees.\n\n#AI #AgenticAI #Automation #Python #Hackathon #BuildInPublic",
    "visibility": "PUBLIC",
    "distribution": {
        "feedDistribution": "MAIN_FEED",
        "targetEntities": [],
        "thirdPartyDistributionChannels": []
    },
    "lifecycleState": "PUBLISHED",
    "isReshareDisabledByAuthor": False
}

post_resp = requests.post(post_url, headers=headers, json=post_data)

print("\nStatus Code:", post_resp.status_code)
print("x-restli-id (Post URN):", post_resp.headers.get("x-restli-id", "Not present"))
print("Raw Response Text:", post_resp.text[:300] if post_resp.text else "Empty response")

if post_resp.status_code in (200, 201):
    print("\nPOST SUCCESSFUL! 🎉")
    post_id = post_resp.headers.get("x-restli-id")
    if post_id:
        print("Post URN/ID:", post_id)
        print("View post: https://www.linkedin.com/feed/update/" + post_id.replace(":", "%3A"))
    else:
        print("No x-restli-id header – profile pe manually check karo.")
    print("LinkedIn profile pe recent activity dekho.")
else:
    print("\nFailed:", post_resp.status_code)
    print("Response:", post_resp.text)
    print("\nCommon issues:")
    print("- 403/Access Denied → w_member_social scope missing ya token invalid/expired → Regenerate token")
    print("- 404 → Endpoint sahi hai (/rest/posts)")
    print("- Invalid version → Linkedin-Version ko latest se update karo (docs check)")
    print("- 400 → Check post_data format, author URN sahi hai")
