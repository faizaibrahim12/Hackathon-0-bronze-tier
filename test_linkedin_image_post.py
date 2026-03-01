import requests
import os
from dotenv import load_dotenv

load_dotenv()
access_token = os.getenv("LINKEDIN_ACCESS_TOKEN")

if not access_token:
    print("Token nahi mila .env se!")
    exit()

headers = {
    "Authorization": f"Bearer {access_token}",
    "Linkedin-Version": "202602",  # agar error to "202506" try karo
    "X-Restli-Protocol-Version": "2.0.0",
    "Content-Type": "application/json"
}

# Tumhara Person URN
person_urn = "urn:li:person:99woVmPA9t"  # yeh sahi hai tumhare pehle test se

# Step 1: Image register (minimal payload – no serviceRelationships)
register_url = "https://api.linkedin.com/rest/images?action=initializeUpload"
register_payload = {
    "initializeUploadRequest": {
        "owner": person_urn
    }
}

print("Step 1: Registering image upload...")
register_resp = requests.post(register_url, headers=headers, json=register_payload)

if register_resp.status_code != 200:
    print("Register failed:", register_resp.status_code, register_resp.text)
    exit()

register_data = register_resp.json()
upload_url = register_data["value"]["uploadUrl"]
image_urn = register_data["value"]["image"]

print("Image Upload URL:", upload_url)
print("Image URN:", image_urn)

# Step 2: Image file upload (binary PUT)
image_path = "test_image.jpg"  # Apni image ka path daal do (JPEG/PNG <5MB)

if not os.path.exists(image_path):
    print(f"Image file nahi mili: {image_path}")
    exit()

with open(image_path, "rb") as image_file:
    upload_headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "image/jpeg"  # PNG ke liye "image/png" change karo
    }
    upload_resp = requests.put(upload_url, headers=upload_headers, data=image_file)

    if upload_resp.status_code not in (200, 201):
        print("Image upload failed:", upload_resp.status_code, upload_resp.text)
        exit()

print("Image uploaded successfully!")

# Step 3: Post create with image
post_url = "https://api.linkedin.com/rest/posts"
post_data = {
    "author": person_urn,
    "commentary": "Image wala awesome test post from AI Employee Vault! Yeh business promotion ke liye best hai. #FaizaWebSolutions #DigitalMarketing",
    "visibility": "PUBLIC",
    "distribution": {
        "feedDistribution": "MAIN_FEED",
        "targetEntities": [],
        "thirdPartyDistributionChannels": []
    },
    "lifecycleState": "PUBLISHED",
    "isReshareDisabledByAuthor": False,
    "content": {
        "media": [
            {
                "status": "READY",
                "media": image_urn
            }
        ]
    }
}

print("\nStep 3: Creating post with image...")
post_resp = requests.post(post_url, headers=headers, json=post_data)

print("Status Code:", post_resp.status_code)
print("x-restli-id (Post URN):", post_resp.headers.get("x-restli-id", "Not present"))
print("Raw Response:", post_resp.text[:500])  # agar kuch hai to dikhao

if post_resp.status_code in (200, 201):
    print("\nIMAGE POST SUCCESSFUL! 🎉🎉")
    post_id = post_resp.headers.get("x-restli-id")
    if post_id:
        print("View post link:", f"https://www.linkedin.com/feed/update/{post_id.replace(':', '%3A')}")
    print("Profile pe check karo – image ke sath post dikhega!")
else:
    print("Post failed:", post_resp.status_code, post_resp.text)