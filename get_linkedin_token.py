# File: get_linkedin_token.py
import os
import webbrowser
from urllib.parse import parse_qs
from http.server import BaseHTTPRequestHandler, HTTPServer
from linkedin_api.clients.auth.client import AuthClient
from dotenv import load_dotenv

load_dotenv()

client_id = os.getenv("LINKEDIN_CLIENT_ID")
client_secret = os.getenv("LINKEDIN_CLIENT_SECRET")
redirect_uri = os.getenv("LINKEDIN_REDIRECT_URI")  # http://localhost:8000

if not all([client_id, client_secret, redirect_uri]):
    print("Error: .env mein client_id, client_secret, redirect_uri missing!")
    exit()

auth_client = AuthClient(
    client_id=client_id,
    client_secret=client_secret,
    redirect_url=redirect_uri
)

# Scopes for posting + profile access
scopes = ["openid", "profile", "w_member_social"]

auth_url = auth_client.generate_member_auth_url(scopes=scopes, state="xyz123")
print("Browser khul raha hai... LinkedIn pe approve karo (sirf posting permission):")
print(auth_url)
webbrowser.open(auth_url)

class OAuthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Success! Window band kar sakte ho ab.")

        query_string = self.path.split('?', 1)[1] if '?' in self.path else ''
        params = parse_qs(query_string)
        code = params.get('code', [None])[0]
        error = params.get('error', [None])[0]

        if error:
            print("LinkedIn Error:", error)
            print("Description:", params.get('error_description', ['No desc'])[0])
            import threading
            threading.Timer(1, lambda: os._exit(0)).start()
            return

        if code:
            try:
                token_info = auth_client.exchange_auth_code_for_access_token(code=code)
                print("\n=== SUCCESS! Access Token Mil Gaya ===\n")
                print("Access Token:", token_info.access_token)
                print("Expires in (seconds):", token_info.expires_in)
                if hasattr(token_info, 'refresh_token'):
                    print("Refresh Token:", token_info.refresh_token)
                print("\n.env mein update kar do:")
                print(f"LINKEDIN_ACCESS_TOKEN={token_info.access_token}")
                if hasattr(token_info, 'refresh_token'):
                    print(f"LINKEDIN_REFRESH_TOKEN={token_info.refresh_token}")
                
                # Auto-save to .env file
                env_path = os.path.join(os.path.dirname(__file__), '.env')
                with open(env_path, 'r') as f:
                    env_content = f.read()
                
                # Replace old token with new one
                import re
                new_token_line = f"LINKEDIN_ACCESS_TOKEN={token_info.access_token}"
                env_content = re.sub(
                    r'LINKEDIN_ACCESS_TOKEN=.*',
                    new_token_line,
                    env_content
                )
                
                with open(env_path, 'w') as f:
                    f.write(env_content)
                
                print(f"\n✓ Token automatically saved to .env!")
            except Exception as e:
                print("Token exchange failed:", str(e))

        import threading
        threading.Timer(1, lambda: os._exit(0)).start()

server = HTTPServer(('localhost', 8000), OAuthHandler)
print("Local server start... Redirect ka wait.")
server.serve_forever()