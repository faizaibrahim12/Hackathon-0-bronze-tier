# WhatsApp Setup Guide - Complete Step by Step 📱

**Goal:** Connect your personal WhatsApp number to AI Employee Vault  
**Time Required:** 15-20 minutes  
**Cost:** FREE (first 1000 conversations/month)

---

## 📋 **Prerequisites**

- [ ] Smartphone with WhatsApp installed
- [ ] Facebook account
- [ ] 15-20 minutes free time
- [ ] Python installed on your computer

---

## **Step 1: Install WhatsApp Business App** ⏱️ 5 minutes

### On Your Phone:

1. **Download WhatsApp Business:**
   - **Android:** [Play Store Link](https://play.google.com/store/apps/details?id=com.whatsapp.w4b)
   - **iPhone:** [App Store Link](https://apps.apple.com/us/app/whatsapp-business/id1386443189)

2. **Open WhatsApp Business:**
   - Accept Terms & Conditions
   - Enter your **current personal WhatsApp number** (same number!)
   - Verify via SMS code

3. **⚠️ IMPORTANT:** 
   - Your personal WhatsApp will automatically upgrade to WhatsApp Business
   - All your chats will transfer automatically
   - No data loss!

4. **Complete Business Profile:**
   - Business Name: `Faiza Web Solutions`
   - Category: `Software Company` or `Business Service`
   - Email: Your email
   - Address: Optional
   - Website: Optional

---

## **Step 2: Create Meta Business Account** ⏱️ 3 minutes

1. **Go to:** https://business.facebook.com/overview

2. **Click "Create Account"**

3. **Fill Details:**
   ```
   Business Name: Faiza Web Solutions
   Your Name: [Your Name]
   Business Email: your-email@example.com
   ```

4. **Click "Submit"**

5. **Verify Email:** Check inbox, click verification link

---

## **Step 3: Create WhatsApp App in Meta Developers** ⏱️ 5 minutes

1. **Go to:** https://developers.facebook.com/apps/

2. **Click "Create App"**

3. **Select Use Case:**
   - Choose **"Other"**
   - Click **"Next"**

4. **Select App Type:**
   - Choose **"Business"**
   - Click **"Next"**

5. **Fill App Details:**
   ```
   App Name: Faiza Web Solutions WhatsApp
   App Contact Email: your-email@example.com
   ```

6. **Click "Create App"**

7. **Add WhatsApp Product:**
   - Scroll down to "Add Products to Your App"
   - Find **"WhatsApp"** box
   - Click **"Set Up"**

---

## **Step 4: Add Phone Number** ⏱️ 3 minutes

1. **Go to:** WhatsApp → API Setup (left sidebar)

2. **Click "Add Phone Number"**

3. **Fill Details:**
   ```
   Phone Number Name: Faiza Web Solutions
   Phone Number: Select your country (Pakistan = +92)
                  Enter your number: 3001234567 (without +92)
   ```

4. **Click "Verify Number"**
   - You'll receive SMS/call on your WhatsApp Business number
   - Enter verification code

5. **✅ Success!** Your number is now connected

---

## **Step 5: Get API Credentials** ⏱️ 2 minutes

1. **Go to:** WhatsApp → API Setup

2. **Copy These Credentials:**

   **A. Phone Number ID:**
   ```
   Look for "Phone number ID"
   Click "Copy" button
   Example: 123456789012345
   ```

   **B. Temporary Access Token:**
   ```
   Look for "Temporary access token"
   Click "Copy" button
   Example: EAABsbCS1fKgBO... (long string)
   ⚠️ This token expires in 24 hours!
   ```

   **C. WhatsApp Business Account ID:**
   ```
   Look for "WhatsApp Business Account ID"
   Click "Copy" button
   Example: 987654321098765
   ```

---

## **Step 6: Update .env File** ⏱️ 1 minute

1. **Open:** `D:\AI_Employee_Vault\.env`

2. **Replace These Lines:**

```env
# BEFORE (replace these lines)
WHATSAPP_BUSINESS_PHONE_ID=your_phone_id_here
WHATSAPP_BUSINESS_TOKEN=your_temporary_access_token_here
WHATSAPP_BUSINESS_NUMBER=923001234567
WHATSAPP_VERIFY_TOKEN=my_verify_token_123
```

```env
# AFTER (paste your credentials)
WHATSAPP_BUSINESS_PHONE_ID=123456789012345
WHATSAPP_BUSINESS_TOKEN=EAABsbCS1fKgBO7ZCZCqL8ZBxKZCZCqL8ZBx...
WHATSAPP_BUSINESS_NUMBER=923001234567
WHATSAPP_VERIFY_TOKEN=my_verify_token_123
```

3. **Save the file**

---

## **Step 7: Install Required Python Packages** ⏱️ 1 minute

Open **Command Prompt** and run:

```bash
cd D:\AI_Employee_Vault
pip install flask requests python-dotenv
```

---

## **Step 8: Setup Webhook with ngrok** ⏱️ 3 minutes

### 8A: Install ngrok

1. **Download:** https://ngrok.com/download
2. **Sign Up:** Free account (required)
3. **Download for Windows:** Click "ngrok for Windows"
4. **Extract:** Unzip `ngrok.exe` to a folder (e.g., `C:\ngrok\`)

### 8B: Connect ngrok to Your Account

```bash
# In Command Prompt
C:\ngrok\ngrok.exe config add-key YOUR_AUTH_TOKEN
```
(Get auth token from ngrok dashboard after signup)

### 8C: Start ngrok

```bash
# In Command Prompt
C:\ngrok\ngrok.exe http 5000
```

**You'll see something like:**
```
Forwarding: https://abc123.ngrok.io -> http://localhost:5000
```

**Copy this URL** (e.g., `https://abc123.ngrok.io`)

---

## **Step 9: Configure Webhook in Meta** ⏱️ 2 minutes

1. **Go to:** WhatsApp → API Setup → Configuration

2. **Click "Edit" (pencil icon)**

3. **Fill Webhook Details:**
   ```
   Callback URL: https://abc123.ngrok.io/webhook
   (Replace abc123 with your ngrok URL)
   
   Verify Token: my_verify_token_123
   (Same as in .env file)
   ```

4. **Click "Verify and Save"**

5. **Subscribe to Messages:**
   - Scroll down to "Webhook fields"
   - Click **"Manage"**
   - Check **"messages"** checkbox
   - Click **"Done"**

---

## **Step 10: Test WhatsApp Integration** ⏱️ 2 minutes

### 10A: Start WhatsApp Watcher

```bash
# Open NEW Command Prompt
cd D:\AI_Employee_Vault
python whatsapp_watcher.py
```

**You should see:**
```
============================================================
📱 WhatsApp Business Watcher (Meta Cloud API)
============================================================

Setup Instructions:
1. Go to: https://developers.facebook.com/apps/
...
Starting server on port 5000...
============================================================
 * Running on http://127.0.0.1:5000
```

### 10B: Send Test Message

1. **Open WhatsApp on your phone**

2. **Send a message to your own business number:**
   ```
   Hi
   ```

3. **Check Command Prompt:**
   ```
   [2026-02-25 10:30:00] 📩 WhatsApp from 923001234567: Hi
   💼 Business lead detected! Triggering agent...
   ✅ LinkedIn post published! ID: urn:li:share:123456789
   ✅ WhatsApp reply sent to 923001234567
   ```

4. **Check Your Phone:**
   - You should receive an auto-reply from your business number!

---

## **✅ Success Checklist**

- [ ] WhatsApp Business app installed
- [ ] Meta Business Account created
- [ ] WhatsApp App created in Meta Developers
- [ ] Phone number added and verified
- [ ] API credentials copied to .env
- [ ] ngrok installed and running
- [ ] Webhook configured in Meta
- [ ] Test message sent and received reply

---

## 🔧 **Troubleshooting**

### **Problem: "Webhook verification failed"**
**Solution:**
- Make sure ngrok is running
- Check Callback URL is correct (https, not http)
- Verify token matches exactly in .env and Meta

### **Problem: "Token expired"**
**Solution:**
- Temporary tokens expire in 24 hours
- Generate new token: WhatsApp → API Setup → Generate Token
- Or create permanent token (see below)

### **Problem: "400 Bad Request"**
**Solution:**
- Check phone number format: `923001234567` (no +, no spaces)
- Verify Phone Number ID is correct

### **Problem: "Messages not received"**
**Solution:**
- Check webhook is subscribed to "messages" field
- Make sure WhatsApp watcher is running
- Check ngrok tunnel is active

---

## 🔐 **Permanent Access Token (Optional but Recommended)**

Temporary tokens expire in 24 hours. For long-term use:

1. **Go to:** Business Settings → Users → System Users

2. **Add System User:**
   ```
   Name: WhatsApp Bot
   Role: Employee
   ```

3. **Assign Assets:**
   - Select System User
   - Click "Add Assets"
   - Select "WhatsApp Business Account"
   - Select your account
   - Check "Manage WhatsApp Business Account"
   - Click "Save Changes"

4. **Generate Token:**
   - Select System User
   - Click "Generate New Token"
   - Select App: "Faiza Web Solutions WhatsApp"
   - Check "whatsapp_business_messaging" permission
   - Click "Generate Token"
   - **Copy and save in .env** (this one doesn't expire!)

---

## 📊 **Free Tier Limits**

| Metric | Limit | Your Usage |
|--------|-------|------------|
| **Service Conversations** | 1000/month | Free |
| **User-Initiated** | Unlimited | Free |
| **Business-Initiated** | Charged after free tier | ~$0.005/message |

**For most small businesses, free tier is sufficient!**

---

## 🚀 **Next Steps**

After WhatsApp is working:

1. **Customize Auto-Reply Messages:**
   - Edit `whatsapp_watcher.py` → `send_whatsapp_reply()` function
   - Add your own business messages

2. **Add More Keywords:**
   - Edit keyword list for lead detection
   - Add services you offer

3. **Test LinkedIn Integration:**
   - When WhatsApp lead comes, LinkedIn post should auto-publish
   - Check your LinkedIn profile for new posts

4. **Setup Automatic Start:**
   - Use Task Scheduler to start watcher on boot
   - See `skills/task_scheduler/` for automation

---

## 📞 **Need Help?**

If you get stuck:

1. **Check Logs:** `Logs/whatsapp.log`
2. **Meta Docs:** https://developers.facebook.com/docs/whatsapp/cloud-api
3. **ngrok Docs:** https://ngrok.com/docs

---

**Good Luck! 🎉**

Once everything is working, your AI Employee will automatically:
- ✅ Receive WhatsApp messages
- ✅ Detect business leads
- ✅ Post on LinkedIn about leads
- ✅ Send auto-replies to customers
