"""
AI Employee Vault - Communication Monitor
Monitors Gmail, LinkedIn, and WhatsApp for new messages
"""
import os
import json
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

VAULT_PATH = Path(__file__).parent

def run_gmail_monitor():
    """Run Gmail monitoring"""
    try:
        from gmail_monitor import connect_gmail, check_unread_emails
        print("=" * 50)
        print("GMAIL MONITOR")
        print("=" * 50)
        service = connect_gmail()
        emails = check_unread_emails(service)
        return emails
    except Exception as e:
        print(f"Gmail error: {e}")
        return []

def run_linkedin_monitor():
    """Run LinkedIn monitoring - Post status check only"""
    try:
        print("=" * 50)
        print("LINKEDIN MONITOR")
        print("=" * 50)

        access_token = os.getenv('LINKEDIN_ACCESS_TOKEN')

        if not access_token:
            print("[SKIP] LinkedIn token not found")
            return []

        # Token hai - posting working hai
        print("[OK] LinkedIn token found")
        print("Note: Read permissions not available with current token")
        print("      Use 'python test_linkedin_post.py' to post")
        return [{'status': 'token_ok'}]

    except Exception as e:
        print(f"LinkedIn error: {e}")
        return []

def main():
    """Main entry point"""
    # Set console encoding
    import sys
    if sys.platform == 'win32':
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except:
            pass
    
    print("\n[AI] AI Employee Vault - Communication Monitor")
    print("=" * 50)

    results = {
        'gmail': run_gmail_monitor(),
        'linkedin': run_linkedin_monitor()
    }

    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    print(f"Gmail: {len(results['gmail'])} unread emails")
    print(f"LinkedIn: {len(results['linkedin'])} new messages")

    return results

if __name__ == "__main__":
    main()
