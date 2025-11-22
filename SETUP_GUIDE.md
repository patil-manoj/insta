# 🚀 Instagram Reels Automation - Complete Setup Guide

**Official Instagram Graph API Implementation**  
*Safe, compliant, and built for long-term automation*

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Step 1: Instagram Business Account Setup](#step-1-instagram-business-account-setup)
4. [Step 2: Facebook App Setup](#step-2-facebook-app-setup)
5. [Step 3: AWS S3 Setup](#step-3-aws-s3-setup)
6. [Step 4: Gemini API Setup](#step-4-gemini-api-setup)
7. [Step 5: Environment Configuration](#step-5-environment-configuration)
8. [Step 6: Installation](#step-6-installation)
9. [Step 7: Testing](#step-7-testing)
10. [Usage](#usage)
11. [Troubleshooting](#troubleshooting)

---

## Overview

This automation system uses **Instagram's official Graph API** to safely upload reels. Here's what it does:

1. 📖 **Extracts content** from PDF books
2. 🤖 **Generates scripts** using Google's Gemini AI
3. 🎤 **Creates audio** using Microsoft Edge TTS (free)
4. 🎬 **Produces videos** with professional styling
5. ☁️ **Uploads to AWS S3** for hosting
6. 📱 **Posts to Instagram** via official API

**Benefits:**
- ✅ **Zero ban risk** - Uses official API
- ✅ **200 posts/day limit** - More than enough
- ✅ **Fully automated** - Set and forget
- ✅ **Low cost** - ~$1-2/month for S3 hosting

---

## Prerequisites

Before starting, you'll need:

- [ ] Instagram account (will convert to Business)
- [ ] Facebook account
- [ ] AWS account (free tier available)
- [ ] Google account (for Gemini API)
- [ ] Python 3.8+ installed
- [ ] Basic command line knowledge

**Estimated Setup Time:** 1-2 hours (one-time)

---

## Step 1: Instagram Business Account Setup

### 1.1 Convert to Business Account

1. Open **Instagram app** on your phone
2. Go to **Settings** → **Account**
3. Tap **Switch to Professional Account**
4. Choose **Creator** or **Business** (either works)
5. Select a category (e.g., "Personal Blog", "Education")
6. Complete the setup

✅ **Checkpoint:** Your profile now shows "Professional Dashboard"

### 1.2 Create Facebook Page

1. Go to [facebook.com/pages/create](https://facebook.com/pages/create)
2. Enter page name (can match your Instagram name)
3. Choose category (same as Instagram)
4. Click **Create Page**

✅ **Checkpoint:** You have a Facebook Page

### 1.3 Link Instagram to Facebook Page

1. In **Instagram app**:
   - Settings → Account → Linked Accounts
   - Select **Facebook**
   - Choose the Page you just created
   - Tap **Link**

✅ **Checkpoint:** Instagram shows "Connected to [Your Page]"

---

## Step 2: Facebook App Setup

### 2.1 Create Meta Developer Account

1. Go to [developers.facebook.com](https://developers.facebook.com/)
2. Click **Get Started**
3. Complete registration (use your Facebook account)

### 2.2 Create Facebook App

1. Click **My Apps** → **Create App**
2. Choose **Business** as app type
3. Fill in details:
   - **App Name:** "Instagram Automation" (or your choice)
   - **Contact Email:** Your email
   - **Business Account:** Create new or select existing
4. Click **Create App**

✅ **Checkpoint:** You're in the app dashboard

### 2.3 Add Instagram Graph API

1. In app dashboard, click **Add Product**
2. Find **Instagram** and click **Set Up**
3. This adds Instagram Graph API to your app

### 2.4 Get Access Token

#### Option 1: Quick Test Token (expires in 1 hour)

1. Go to [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
2. Select your app from dropdown
3. Click **Generate Access Token**
4. Grant permissions:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_read_engagement`
   - `pages_show_list`
5. Copy the token

⚠️ **Note:** This token expires quickly. Use for testing only.

#### Option 2: Long-Lived Token (recommended, 60 days)

1. Get short-lived token from Option 1
2. Open terminal and run:

```bash
curl -X GET "https://graph.facebook.com/v18.0/oauth/access_token?grant_type=fb_exchange_token&client_id=YOUR_APP_ID&client_secret=YOUR_APP_SECRET&fb_exchange_token=SHORT_LIVED_TOKEN"
```

Replace:
- `YOUR_APP_ID`: From app dashboard → Settings → Basic
- `YOUR_APP_SECRET`: From app dashboard → Settings → Basic
- `SHORT_LIVED_TOKEN`: Token from Option 1

3. Copy the `access_token` from response

#### Option 3: Never-Expiring Page Token (best for automation)

1. Get long-lived token from Option 2
2. Get your Page access token:

```bash
curl -X GET "https://graph.facebook.com/v18.0/me/accounts?access_token=LONG_LIVED_TOKEN"
```

3. Find your Page in the response
4. Copy its `access_token` (this never expires!)

✅ **Checkpoint:** You have a Page access token

### 2.5 Get Instagram Account ID

```bash
curl -X GET "https://graph.facebook.com/v18.0/PAGE_ID?fields=instagram_business_account&access_token=PAGE_ACCESS_TOKEN"
```

Replace:
- `PAGE_ID`: From the response in Option 3
- `PAGE_ACCESS_TOKEN`: Page token from Option 3

Copy the `instagram_business_account.id` from response.

✅ **Checkpoint:** You have Instagram Account ID

---

## Step 3: AWS S3 Setup

### 3.1 Create AWS Account

1. Go to [aws.amazon.com](https://aws.amazon.com/)
2. Click **Create an AWS Account**
3. Complete registration (credit card required, but we'll use free tier)

### 3.2 Create S3 Bucket

1. Go to [S3 Console](https://s3.console.aws.amazon.com/)
2. Click **Create bucket**
3. Configure:
   - **Bucket name:** `instagram-reels-videos-[your-name]` (must be globally unique)
   - **Region:** Choose closest to you (e.g., `us-east-1`)
   - **Block Public Access:** UNCHECK all boxes (we need public access)
   - **Acknowledge** the warning
4. Click **Create bucket**

### 3.3 Configure Bucket for Public Access

1. Click on your bucket
2. Go to **Permissions** tab
3. Scroll to **Bucket policy**
4. Click **Edit** and paste:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::YOUR-BUCKET-NAME/*"
        }
    ]
}
```

Replace `YOUR-BUCKET-NAME` with your actual bucket name.

5. Click **Save changes**

### 3.4 Create IAM User for API Access

1. Go to [IAM Console](https://console.aws.amazon.com/iam/)
2. Click **Users** → **Add users**
3. User name: `instagram-automation`
4. Select **Access key - Programmatic access**
5. Click **Next: Permissions**
6. Click **Attach existing policies directly**
7. Search and select **AmazonS3FullAccess**
8. Click **Next** through to **Create user**
9. **IMPORTANT:** Copy the **Access Key ID** and **Secret Access Key**
   - You won't see the secret key again!

✅ **Checkpoint:** You have AWS credentials

---

## Step 4: Gemini API Setup

### 4.1 Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with Google account
3. Click **Create API Key**
4. Copy the API key

✅ **Checkpoint:** You have Gemini API key

---

## Step 5: Environment Configuration

### 5.1 Create .env File

1. In your project directory, copy the example:

```bash
cp .env.example.new .env
```

2. Open `.env` in a text editor

3. Fill in all the values:

```ini
# Instagram Graph API
INSTAGRAM_ACCESS_TOKEN=your_page_access_token_from_step_2.4
INSTAGRAM_ACCOUNT_ID=your_instagram_account_id_from_step_2.5

# AWS S3
AWS_ACCESS_KEY_ID=your_aws_access_key_from_step_3.4
AWS_SECRET_ACCESS_KEY=your_aws_secret_key_from_step_3.4
AWS_S3_BUCKET_NAME=your-bucket-name-from-step_3.2
AWS_S3_REGION=us-east-1

# Gemini AI
GEMINI_API_KEY=your_gemini_api_key_from_step_4.1
```

4. Save the file

✅ **Checkpoint:** `.env` file is configured

---

## Step 6: Installation

### 6.1 Install Python Dependencies

```bash
# Install all required packages
pip install -r requirements_new.txt
```

### 6.2 Verify Installation

```bash
python -c "import boto3, google.generativeai, edge_tts, moviepy; print('✅ All packages installed!')"
```

✅ **Checkpoint:** All dependencies installed

---

## Step 7: Testing

### 7.1 Test Instagram Connection

```bash
python instagram_uploader.py
```

Expected output:
```
✅ Instagram Graph API Uploader initialized
✅ Connected to Instagram account: @your_username
   Followers: 123
   Posts: 45
✅ Setup verified! Ready to upload reels.
```

### 7.2 Test Video Generation (No Upload)

```bash
python main_clean.py --pdf "test_book.pdf"
```

This will:
1. Extract content from PDF
2. Generate script with AI
3. Create audio
4. Produce video
5. Save to `output/` folder

### 7.3 Test Full Workflow (With Upload)

```bash
python main_clean.py --pdf "test_book.pdf" --upload
```

This will do everything above PLUS upload to Instagram!

✅ **Checkpoint:** Everything works!

---

## Usage

### Basic Commands

```bash
# Generate 1 reel (no upload)
python main_clean.py --pdf "your_book.pdf"

# Generate and upload 1 reel
python main_clean.py --pdf "your_book.pdf" --upload

# Generate 3 reels
python main_clean.py --pdf "your_book.pdf" --count 3

# Generate and upload 3 reels
python main_clean.py --pdf "your_book.pdf" --count 3 --upload
```

### Scheduling Daily Posts

**Windows (Task Scheduler):**

1. Open Task Scheduler
2. Create Basic Task
3. Name: "Instagram Reel Daily"
4. Trigger: Daily at your preferred time
5. Action: Start a program
   - Program: `python`
   - Arguments: `main_clean.py --pdf "your_book.pdf" --upload`
   - Start in: `C:\path\to\your\project`

**Linux/Mac (cron):**

```bash
# Edit crontab
crontab -e

# Add line (runs daily at 9 AM)
0 9 * * * cd /path/to/project && python main_clean.py --pdf "your_book.pdf" --upload
```

---

## Troubleshooting

### Error: "Missing required environment variables"

**Solution:** Check your `.env` file. Make sure all values are filled in and don't contain placeholder text like "your_token_here".

### Error: "Failed to connect to Instagram"

**Possible causes:**
1. Access token expired → Get new token (Step 2.4)
2. Wrong Account ID → Verify ID (Step 2.5)
3. App not approved → Check app status in Facebook Developer Console

### Error: "Failed to upload to S3"

**Possible causes:**
1. Wrong AWS credentials → Verify keys (Step 3.4)
2. Bucket doesn't exist → Check bucket name (Step 3.2)
3. Permissions issue → Verify IAM user has S3 access

### Error: "Video URL not accessible"

**Possible causes:**
1. Bucket not public → Check bucket policy (Step 3.3)
2. Wrong region → Verify region matches in .env

### Error: "GEMINI_API_KEY not found"

**Solution:** Get API key from Google AI Studio (Step 4.1) and add to `.env`

### Videos generated but not uploading

**Check:**
1. Run with `--upload` flag
2. Verify Instagram connection: `python instagram_uploader.py`
3. Check logs in `logs/` folder for detailed errors

---

## Cost Breakdown

| Service | Cost | Notes |
|---------|------|-------|
| **Instagram Graph API** | FREE | Official API, no limits for our use |
| **Gemini API** | FREE | Generous free tier |
| **Edge TTS** | FREE | Microsoft's free TTS |
| **AWS S3** | ~$0.01-0.05/video | Free tier: 5GB storage, 20K requests |

**Total:** ~$1-2/month for 30 videos (1 per day)

---

## Next Steps

1. ✅ Complete all setup steps above
2. ✅ Test with a sample PDF
3. ✅ Generate your first reel
4. ✅ Upload to Instagram
5. ✅ Set up daily automation
6. ✅ Monitor and enjoy! 🎉

---

## Support

**Documentation:**
- Instagram Graph API: https://developers.facebook.com/docs/instagram-api
- AWS S3: https://docs.aws.amazon.com/s3/
- Gemini API: https://ai.google.dev/docs

**Logs:**
- Check `logs/` folder for detailed execution logs
- Each run creates a dated log file

---

## Summary

You now have a **fully automated, safe, and compliant** Instagram Reels system that:

✅ Uses official Instagram API (no ban risk)  
✅ Costs less than $2/month  
✅ Generates professional reels from any PDF  
✅ Posts automatically on schedule  
✅ Scales to 200 posts/day if needed  

**Enjoy your automated Instagram presence! 🚀**
