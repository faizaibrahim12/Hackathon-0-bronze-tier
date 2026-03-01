"""
LinkedIn Monitor - Direct Login (No API)
Uses selenium to login and check notifications
"""
import os
import sys
import time
from dotenv import load_dotenv

load_dotenv()

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
except ImportError:
    print("Selenium install nahi hai!")
    print("Run: pip install selenium")
    sys.exit(1)

LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")

if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
    print("Error: .env mein LINKEDIN_EMAIL aur LINKEDIN_PASSWORD set karo!")
    sys.exit(1)

def check_linkedin():
    """Check LinkedIn notifications using browser"""
    
    # Chrome options
    options = Options()
    options.add_argument("--headless")  # No browser window
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    print("Chrome browser start ho raha hai...")
    driver = webdriver.Chrome(options=options)
    
    try:
        # LinkedIn login
        print("LinkedIn login ho raha hai...")
        driver.get("https://www.linkedin.com/login")
        
        # Wait for login page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        
        # Enter credentials
        driver.find_element(By.ID, "username").send_keys(LINKEDIN_EMAIL)
        driver.find_element(By.ID, "password").send_keys(LINKEDIN_PASSWORD)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Wait for login to complete
        time.sleep(5)
        
        # Check if login successful
        if "feed" in driver.current_url or "mynetwork" in driver.current_url:
            print("✓ Login successful!")
            
            # Go to notifications page
            driver.get("https://www.linkedin.com/notifications/")
            time.sleep(3)
            
            # Get notification count
            try:
                notif_badge = driver.find_element(By.CSS_SELECTOR, ".notifications-nav__badge")
                count = notif_badge.text
                print(f"\n✓ {count} new notifications!")
            except:
                print("✓ No new notifications")
            
            # Get recent notifications
            try:
                notifs = driver.find_elements(By.CSS_SELECTOR, ".notification-item")
                print(f"\nRecent {min(len(notifs), 5)} notifications:\n")
                
                for i, notif in enumerate(notifs[:5], 1):
                    try:
                        text = notif.text[:150]
                        print(f"{i}. {text}...")
                    except:
                        pass
            except Exception as e:
                print(f"Notifications parse error: {e}")
            
            return True
        else:
            print("✗ Login failed! Check credentials.")
            print(f"Current URL: {driver.current_url}")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False
    finally:
        driver.quit()
        print("\nBrowser closed.")

if __name__ == "__main__":
    print("=" * 50)
    print("LINKEDIN MONITOR (Direct Login)")
    print("=" * 50)
    check_linkedin()
