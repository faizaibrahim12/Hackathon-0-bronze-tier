import os
import requests
import json
from datetime import datetime, timedelta
import uuid
from urllib.parse import urlparse
import re
import time

class LinkedInPoster:
    def __init__(self, obsidian_vault_path="D:\\AI_Employee_Vault", access_token=None):
        self.obsidian_vault_path = obsidian_vault_path
        self.access_token = access_token
        self.base_url = "https://api.linkedin.com/v2"
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'X-Restli-Protocol-Version': '2.0.0',
            'Content-Type': 'application/json'
        }
        self.pending_approval_path = os.path.join(self.obsidian_vault_path, "Pending_Approval")
        self.approved_posts_path = os.path.join(self.obsidian_vault_path, "Approved")
        
        # Create directories if they don't exist
        os.makedirs(self.pending_approval_path, exist_ok=True)
        os.makedirs(self.approved_posts_path, exist_ok=True)

    def generate_post_content(self, topic=None, post_type="value-tip"):
        """Generate LinkedIn post content based on topic and type"""
        if post_type == "value-tip":
            tips = [
                "Here are 5 ways to improve your productivity:\n1. Prioritize tasks using the Eisenhower Matrix\n2. Take regular breaks to maintain focus\n3. Minimize distractions during deep work\n4. Set clear boundaries between work and personal time\n5. Reflect on your day to identify improvement areas",
                "The importance of networking in today's digital age:\n- Build genuine relationships, not just connections\n- Share valuable content that helps others\n- Engage meaningfully with your network's posts\n- Offer help before asking for favors\n- Follow up consistently but not intrusively",
                "Why customer feedback is crucial for business growth:\n- It reveals blind spots in your offerings\n- Helps prioritize product improvements\n- Builds stronger customer relationships\n- Provides social proof for new prospects\n- Guides strategic decision-making"
            ]
            content = tips[0] if not topic else f"Topic: {topic}\n\n{tips[hash(topic) % len(tips)]}"
            
        elif post_type == "case-study":
            content = f"Case Study: How we helped a client achieve 300% ROI in 6 months\n\nChallenge: {topic or 'Scaling their digital presence'}\n\nSolution: Strategic implementation of modern techniques\n\nResults: Significant improvement in key metrics\n\nKey takeaway: Success comes from focusing on the right metrics"
            
        elif post_type == "industry-insight":
            content = f"Industry Insight: {topic or 'The Future of Digital Transformation'}\n\nKey trends shaping the industry:\n- Technology advancement\n- Changing consumer behaviors\n- Regulatory developments\n\nWhat this means for businesses:\n- Need for agility\n- Investment in innovation\n- Focus on customer experience"
        else:
            content = f"LinkedIn Post: {topic or 'Check out this valuable insight!'}\n\nThis post provides value to your network by sharing important insights about the industry.\n\nWhat are your thoughts on this topic?"
        
        return content

    def create_approval_request(self, post_content, post_title="LinkedIn Post"):
        """Create a pending approval request in the /Pending_Approval folder"""
        filename = f"pending_linkedin_post_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{str(uuid.uuid4())[:8]}.md"
        filepath = os.path.join(self.pending_approval_path, filename)
        
        # Create content for the approval request
        content = f"""# LinkedIn Post Approval Request

**Title:** {post_title}
**Generated:** {datetime.now().isoformat()}

## Post Content
{post_content}

## Call to Action
{self.generate_cta()}

## Approval Status
**Status:** PENDING
**Action Required:** Write "APPROVED" or "REJECTED" below this line

---

**Instructions:**
1. Review the post content above
2. If approved, change "PENDING" to "APPROVED" and add your approval timestamp
3. If rejected, change "PENDING" to "REJECTED" and add reason for rejection
4. The system will automatically process your decision

**Approval/Rejection:**

**Timestamp:**
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Created approval request: {filename}")
        return filepath

    def generate_cta(self):
        """Generate appropriate call-to-action for the post"""
        ctas = [
            "What are your thoughts on this? I'd love to hear your perspective in the comments!",
            "Have you experienced something similar? Share your insights below!",
            "Connect with me if you'd like to discuss this further.",
            "Feel free to share this post if you found it valuable!",
            "Would you approach this differently? Let me know in the comments!"
        ]
        return ctas[hash(str(datetime.now())) % len(ctas)]

    def check_approval_status(self, approval_file_path):
        """Check if the post has been approved or rejected"""
        try:
            with open(approval_file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if "APPROVED" in content.upper():
                # Update status to reflect approval
                lines = content.split('\n')
                for i, line in enumerate(lines):
                    if "Status:" in line:
                        lines[i] = f"**Status:** APPROVED ON {datetime.now().isoformat()}"
                        break
                
                # Write back the updated content
                with open(approval_file_path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(lines))
                
                return "APPROVED"
            elif "REJECTED" in content.upper():
                # Update status to reflect rejection
                lines = content.split('\n')
                for i, line in enumerate(lines):
                    if "Status:" in line:
                        lines[i] = f"**Status:** REJECTED ON {datetime.now().isoformat()}"
                        break
                
                # Write back the updated content
                with open(approval_file_path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(lines))
                
                return "REJECTED"
            else:
                return "PENDING"
        except Exception as e:
            print(f"Error checking approval status: {str(e)}")
            return "ERROR"

    def post_to_linkedin(self, post_content, cta=None):
        """Post content to LinkedIn using the API"""
        if not self.access_token:
            print("No access token provided. LinkedIn API access required.")
            return False
        
        try:
            # Construct the post content
            full_content = post_content
            if cta:
                full_content += f"\n\n{cta}"
            
            # Prepare the post payload for LinkedIn
            post_payload = {
                "author": f"urn:li:person:{self.get_current_user_id()}",  # Would need to get actual user ID
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": full_content
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            # Make the API call to create the post
            post_url = f"{self.base_url}/ugcPosts"
            response = requests.post(post_url, headers=self.headers, json=post_payload)
            
            if response.status_code in [200, 201]:
                print("Successfully posted to LinkedIn!")
                return True
            else:
                print(f"Failed to post to LinkedIn: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"Error posting to LinkedIn: {str(e)}")
            return False

    def get_current_user_id(self):
        """Get the current user's LinkedIn ID"""
        if not self.access_token:
            return None
        
        try:
            profile_url = f"{self.base_url}/me"
            response = requests.get(profile_url, headers=self.headers)
            
            if response.status_code == 200:
                profile_data = response.json()
                # Extract the user ID from the response
                # This is a simplified approach - actual implementation may vary
                return profile_data.get('id', 'UNKNOWN')
            else:
                print(f"Could not retrieve user profile: {response.status_code}")
                return None
        except Exception as e:
            print(f"Error getting user ID: {str(e)}")
            return None

    def process_pending_approvals(self):
        """Process all pending approval requests"""
        processed_count = 0
        
        for filename in os.listdir(self.pending_approval_path):
            if filename.startswith("pending_linkedin_post_") and filename.endswith(".md"):
                filepath = os.path.join(self.pending_approval_path, filename)
                
                status = self.check_approval_status(filepath)
                
                if status == "APPROVED":
                    # Extract post content from the file
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # Extract the post content section
                    post_match = re.search(r'## Post Content\n(.+?)\n## Call to Action', content, re.DOTALL)
                    cta_match = re.search(r'## Call to Action\n(.+?)\n## Approval Status', content, re.DOTALL)
                    
                    if post_match:
                        post_content = post_match.group(1).strip()
                        cta = cta_match.group(1).strip() if cta_match else None
                        
                        # Post to LinkedIn
                        if self.post_to_linkedin(post_content, cta):
                            # Move to approved folder
                            approved_filename = filename.replace("pending_", "approved_")
                            approved_filepath = os.path.join(self.approved_posts_path, approved_filename)
                            
                            # Read the content again to update the status
                            with open(filepath, 'r', encoding='utf-8') as f:
                                content = f.read()
                            
                            # Update the status in content
                            content = content.replace("**Status:** PENDING", f"**Status:** POSTED TO LINKEDIN ON {datetime.now().isoformat()}")
                            
                            # Write to approved folder
                            with open(approved_filepath, 'w', encoding='utf-8') as f:
                                f.write(content)
                            
                            # Remove the original pending file
                            os.remove(filepath)
                            
                            print(f"Posted and moved to approved: {approved_filename}")
                        
                    processed_count += 1
                    
                elif status == "REJECTED":
                    # Move to approved folder with rejected status
                    rejected_filename = filename.replace("pending_", "rejected_")
                    rejected_filepath = os.path.join(self.approved_posts_path, rejected_filename)
                    
                    # Update the status in content
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    content = content.replace("**Status:** PENDING", f"**Status:** REJECTED ON {datetime.now().isoformat()}")
                    
                    with open(rejected_filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    
                    # Remove the original pending file
                    os.remove(filepath)
                    
                    print(f"Rejected and moved to archive: {rejected_filename}")
                    processed_count += 1
        
        return processed_count

    def create_and_submit_post(self, topic=None, post_type="value-tip", title="LinkedIn Post"):
        """Create a post and submit for approval"""
        post_content = self.generate_post_content(topic, post_type)
        approval_file_path = self.create_approval_request(post_content, title)
        
        print(f"Post created and submitted for approval: {approval_file_path}")
        print("Please review and approve the post in the Pending_Approval folder.")
        
        return approval_file_path

# Alternative approach using web automation (requires selenium)
class LinkedInWebPoster:
    def __init__(self, obsidian_vault_path="D:\\AI_Employee_Vault", username=None, password=None):
        self.obsidian_vault_path = obsidian_vault_path
        self.username = username
        self.password = password
        self.pending_approval_path = os.path.join(self.obsidian_vault_path, "Pending_Approval")
        self.approved_posts_path = os.path.join(self.obsidian_vault_path, "Approved")
        
        # Create directories if they don't exist
        os.makedirs(self.pending_approval_path, exist_ok=True)
        os.makedirs(self.approved_posts_path, exist_ok=True)
        
        try:
            from selenium import webdriver
            from selenium.webdriver.common.by import By
            from selenium.webdriver.support.ui import WebDriverWait
            from selenium.webdriver.support import expected_conditions as EC
            from selenium.webdriver.chrome.options import Options
            
            self.driver = None
            self.wait = None
        except ImportError:
            print("Selenium not installed. Install with: pip install selenium")

    def setup_driver(self):
        """Setup the web driver for LinkedIn posting"""
        try:
            from selenium import webdriver
            from selenium.webdriver.chrome.options import Options
            from selenium.webdriver.support.ui import WebDriverWait
            
            chrome_options = Options()
            # Comment out headless mode so you can see what's happening
            # chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            
            self.driver = webdriver.Chrome(options=chrome_options)
            self.wait = WebDriverWait(self.driver, 10)
            
            return True
        except Exception as e:
            print(f"Error setting up web driver: {str(e)}")
            return False

    def login_to_linkedin(self):
        """Login to LinkedIn using credentials"""
        if not self.username or not self.password:
            print("Username and password required for LinkedIn web posting")
            return False
        
        try:
            self.driver.get("https://www.linkedin.com/login")
            
            # Find and fill login fields
            username_field = self.wait.until(EC.presence_of_element_located((By.ID, "username")))
            username_field.send_keys(self.username)
            
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys(self.password)
            
            # Submit login form
            login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            login_button.click()
            
            # Wait for login to complete
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "share-box-feed-entry__trigger")))
            
            return True
        except Exception as e:
            print(f"Error logging in to LinkedIn: {str(e)}")
            return False

    def post_to_linkedin_web(self, post_content, cta=None):
        """Post content to LinkedIn using web automation"""
        try:
            # Find the share box and click it
            share_box = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "share-box-feed-entry__trigger")))
            share_box.click()
            
            # Wait for the text area to appear
            text_area = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "mentions-texteditor__contenteditable")))
            
            # Add the post content
            full_content = post_content
            if cta:
                full_content += f"\n\n{cta}"
            
            text_area.send_keys(full_content)
            
            # Find and click the post button
            post_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'share-actions__primary-action-btn') and contains(text(), 'Post')]")))
            post_button.click()
            
            print("Successfully posted to LinkedIn via web automation!")
            return True
        except Exception as e:
            print(f"Error posting to LinkedIn via web: {str(e)}")
            return False

    def create_and_submit_post(self, topic=None, post_type="value-tip", title="LinkedIn Post"):
        """Create a post and submit for approval (same as API version)"""
        # Reuse the same logic from the API version for content generation and approval
        from linkedin_poster import LinkedInPoster  # Import the base class for content generation
        
        # For simplicity in this implementation, we'll just reuse the content generation
        # In a real implementation, we'd have shared utilities
        if post_type == "value-tip":
            tips = [
                "Here are 5 ways to improve your productivity:\n1. Prioritize tasks using the Eisenhower Matrix\n2. Take regular breaks to maintain focus\n3. Minimize distractions during deep work\n4. Set clear boundaries between work and personal time\n5. Reflect on your day to identify improvement areas",
                "The importance of networking in today's digital age:\n- Build genuine relationships, not just connections\n- Share valuable content that helps others\n- Engage meaningfully with your network's posts\n- Offer help before asking for favors\n- Follow up consistently but not intrusively",
                "Why customer feedback is crucial for business growth:\n- It reveals blind spots in your offerings\n- Helps prioritize product improvements\n- Builds stronger customer relationships\n- Provides social proof for new prospects\n- Guides strategic decision-making"
            ]
            post_content = tips[0] if not topic else f"Topic: {topic}\n\n{tips[hash(topic) % len(tips)]}"
        elif post_type == "case-study":
            post_content = f"Case Study: How we helped a client achieve 300% ROI in 6 months\n\nChallenge: {topic or 'Scaling their digital presence'}\n\nSolution: Strategic implementation of modern techniques\n\nResults: Significant improvement in key metrics\n\nKey takeaway: Success comes from focusing on the right metrics"
        else:
            post_content = f"LinkedIn Post: {topic or 'Check out this valuable insight!'}\n\nThis post provides value to your network by sharing important insights about the industry.\n\nWhat are your thoughts on this topic?"
        
        # Create approval request
        filename = f"pending_linkedin_post_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{str(uuid.uuid4())[:8]}.md"
        filepath = os.path.join(self.pending_approval_path, filename)
        
        # Create content for the approval request
        content = f"""# LinkedIn Post Approval Request

**Title:** {title}
**Generated:** {datetime.now().isoformat()}

## Post Content
{post_content}

## Call to Action
What are your thoughts on this? I'd love to hear your perspective in the comments!

## Approval Status
**Status:** PENDING
**Action Required:** Write "APPROVED" or "REJECTED" below this line

---

**Instructions:**
1. Review the post content above
2. If approved, change "PENDING" to "APPROVED" and add your approval timestamp
3. If rejected, change "PENDING" to "REJECTED" and add reason for rejection
4. The system will automatically process your decision

**Approval/Rejection:**

**Timestamp:**
"""
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"Created approval request: {filename}")
        return filepath


# Example usage
if __name__ == "__main__":
    print("LinkedIn Poster initialized. See documentation for setup instructions.")