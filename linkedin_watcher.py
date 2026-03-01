# File: linkedin_watcher.py
import requests
import time
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")

print(f"DEBUG: ACCESS_TOKEN = {'FOUND' if ACCESS_TOKEN else 'None'}")

if not ACCESS_TOKEN:
    print("Token nahi mila .env se!")
    exit()

HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Linkedin-Version": "202602",
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

# Tumhara person URN
PERSON_URN = "urn:li:person:99woVmPA9t"

def get_profile():
    """Get own profile info - test if API is working"""
    # Use /userinfo endpoint (works with openid scope)
    url = "https://api.linkedin.com/v2/userinfo"
    resp = requests.get(url, headers=HEADERS)

    if resp.status_code == 200:
        data = resp.json()
        print("[OK] API Connected!")
        print(f"  User ID: {data.get('sub', 'N/A')}")
        return data
    else:
        print(f"[ERROR] API Error: {resp.status_code}")
        print(f"  Response: {resp.text[:200]}")
        return None

def get_feed_posts():
    """Get recent posts from your feed instead of notifications"""
    url = "https://api.linkedin.com/rest/feed/posts"
    params = {
        "q": "members",
        "members": f"List({PERSON_URN})",
        "count": 5
    }
    resp = requests.get(url, headers=HEADERS, params=params)
    
    if resp.status_code == 200:
        data = resp.json()
        elements = data.get("elements", [])
        return elements
    else:
        print(f"Feed fetch failed: {resp.status_code}")
        return []

def process_post(post):
    """Process a single post"""
    created = post.get('created', {}).get('time', 0)
    commentary = post.get('commentary', 'No text')
    visibility = post.get('visibility', 'UNKNOWN')
    
    # Convert timestamp to datetime
    if created:
        dt = datetime.fromtimestamp(created / 1000)
        date_str = dt.strftime('%Y-%m-%d %H:%M:%S')
    else:
        date_str = 'Unknown'
    
    print(f"\n[POST] [{visibility}]")
    print(f"   Date: {date_str}")
    print(f"   Text: {commentary[:100]}...")
    print(f"   URN: {post.get('urn', 'N/A')}")

print("LinkedIn Watcher")
print("=" * 50)

# Test API connection
profile = get_profile()

if profile:
    # Get your recent posts
    print("\nFetching your recent posts...")
    posts = get_feed_posts()
    
    if posts:
        print(f"[OK] Found {len(posts)} recent post(s):\n")
        for post in posts:
            process_post(post)
    else:
        print("No recent posts found.")
    
    print("\n" + "=" * 50)
    print("Note: LinkedIn notifications API is deprecated.")
    print("Use 'python linkedin_direct.py' for browser-based notifications.")
else:
    print("\nAPI connection failed. Token may be expired.")
    print("Re-authorize using: python get_linkedin_token.py")