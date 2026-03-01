"""
LinkedIn Monitor - Uses linkedin-api library
Requires: pip install linkedin-api
"""
import os
import sys
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

try:
    from linkedin_api import Linkedin
except ImportError:
    print("linkedin-api library install nahi hai!")
    print("Run: pip install linkedin-api")
    sys.exit(1)

LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")

if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
    print("Error: .env mein LINKEDIN_EMAIL aur LINKEDIN_PASSWORD set karo!")
    print("Example:")
    print("  LINKEDIN_EMAIL=your.email@example.com")
    print("  LINKEDIN_PASSWORD=your_password")
    sys.exit(1)

def check_linkedin_notifications():
    """Check LinkedIn notifications"""
    try:
        print(f"Logging in as {LINKEDIN_EMAIL}...")
        api = Linkedin(LINKEDIN_EMAIL, LINKEDIN_PASSWORD)
        print("✓ Login successful!")
        
        # Get profile info
        profile = api.get_profile()
        print(f"Profile: {profile.get('firstName', 'N/A')} {profile.get('lastName', 'N/A')}")
        
        # Get notifications
        notifications = api.get_notifications()
        
        if not notifications:
            print("✓ No new notifications")
            return []
        
        print(f"\n✓ {len(notifications)} notifications found:\n")
        
        for i, notif in enumerate(notifications[:10], 1):  # Sirf pehle 10
            created = notif.get('createdAt', 'Unknown')
            message = notif.get('message', 'No message')
            notif_type = notif.get('type', 'Unknown')
            
            print(f"{i}. [{notif_type}]")
            print(f"   Message: {message[:100]}...")
            print(f"   Time: {datetime.fromtimestamp(created/1000) if isinstance(created, int) else created}")
            print()
        
        return notifications
        
    except Exception as e:
        print(f"Error: {e}")
        if "2FA" in str(e) or "two-factor" in str(e):
            print("\nLinkedIn 2FA enabled hai. App password use karo ya 2FA disable karo.")
        elif "login" in str(e).lower() or "credential" in str(e).lower():
            print("\nLogin failed! Email/password check karo.")
        return []

if __name__ == "__main__":
    print("=" * 50)
    print("LINKEDIN NOTIFICATION MONITOR")
    print("=" * 50)
    check_linkedin_notifications()
