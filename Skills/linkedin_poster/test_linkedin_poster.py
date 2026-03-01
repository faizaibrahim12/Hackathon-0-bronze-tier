# Test script for LinkedIn Poster
# This script tests the LinkedIn Poster functionality

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))

from linkedin_poster import LinkedInPoster, LinkedInWebPoster

def test_linkedin_poster_api():
    """Test the LinkedIn Poster API functionality"""
    print("Testing LinkedIn Poster (API approach)...")
    
    # Note: This requires a valid LinkedIn API access token
    # which typically requires LinkedIn partner program access
    access_token = input("Enter your LinkedIn API access token (or press Enter to skip): ").strip()
    
    if not access_token:
        print("No access token provided, skipping API test")
        return False
    
    try:
        poster = LinkedInPoster(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            access_token=access_token
        )
        print("LinkedIn Poster (API) initialized successfully")
        
        # Generate and submit a test post
        print("Generating and submitting a test post for approval...")
        approval_file = poster.create_and_submit_post(
            topic="The importance of networking",
            post_type="value-tip",
            title="Networking Insights"
        )
        
        print(f"Test post submitted for approval: {approval_file}")
        
        # Process any pending approvals (there shouldn't be any yet)
        processed_count = poster.process_pending_approvals()
        print(f"Processed {processed_count} pending approval requests.")
        
        return True
        
    except Exception as e:
        print(f"Error during API test: {str(e)}")
        return False

def test_linkedin_poster_web():
    """Test the LinkedIn Poster Web Automation functionality"""
    print("\nTesting LinkedIn Poster (Web Automation approach)...")
    
    username = input("Enter your LinkedIn username/email (or press Enter to skip): ").strip()
    
    if not username:
        print("No username provided, skipping web automation test")
        return False
    
    try:
        password = input("Enter your LinkedIn password: ").strip()
        
        poster = LinkedInWebPoster(
            obsidian_vault_path="D:\\AI_Employee_Vault",
            username=username,
            password=password
        )
        print("LinkedIn Poster (Web) initialized successfully")
        
        # Generate and submit a test post
        print("Generating and submitting a test post for approval...")
        approval_file = poster.create_and_submit_post(
            topic="The importance of networking",
            post_type="value-tip",
            title="Networking Insights"
        )
        
        print(f"Test post submitted for approval: {approval_file}")
        
        return True
        
    except Exception as e:
        print(f"Error during web automation test: {str(e)}")
        return False

def test_content_generation():
    """Test the content generation functionality"""
    print("\nTesting content generation...")
    
    try:
        # Test with API poster (will work without token for content gen)
        poster = LinkedInPoster(obsidian_vault_path="D:\\AI_Employee_Vault")
        
        # Test different types of content generation
        tip_content = poster.generate_post_content("productivity", "value-tip")
        print(f"Generated value tip:\n{tip_content}\n")
        
        case_study_content = poster.generate_post_content("ROI improvement", "case-study")
        print(f"Generated case study:\n{case_study_content}\n")
        
        insight_content = poster.generate_post_content("digital transformation", "industry-insight")
        print(f"Generated industry insight:\n{insight_content}\n")
        
        # Test CTA generation
        cta = poster.generate_cta()
        print(f"Generated CTA: {cta}\n")
        
        print("Content generation test completed successfully!")
        return True
        
    except Exception as e:
        print(f"Error during content generation test: {str(e)}")
        return False

if __name__ == "__main__":
    print("LinkedIn Poster Test Suite")
    print("==========================")
    
    # Test content generation first (doesn't require credentials)
    content_success = test_content_generation()
    
    # Then test with credentials if provided
    api_success = test_linkedin_poster_api()
    web_success = test_linkedin_poster_web()
    
    if not api_success and not web_success:
        print("\nAPI and web tests skipped due to missing credentials.")
        print("Content generation test status:", "PASS" if content_success else "FAIL")
    else:
        print("\nTest completed!")
        print("Content generation:", "PASS" if content_success else "FAIL")
        print("API approach:", "PASS" if api_success else "FAIL")
        print("Web approach:", "PASS" if web_success else "FAIL")