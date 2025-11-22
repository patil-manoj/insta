# 🎬 Instagram Reels Automation

**Automated Instagram Reels Generator using Official Graph API**

Generate and upload professional Instagram Reels automatically from PDF books using AI.

---

## ✨ Features

- 📖 Extract content from PDF books
- 🤖 AI-powered scripts (Google Gemini)
- 🎤 Professional voiceovers (Microsoft Edge TTS - free)
- 🎬 Auto-generated videos with text overlays
- ☁️ Cloud hosting (AWS S3)
- 📱 Official Instagram API (zero ban risk)
- ⏰ Daily scheduling support

---

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy template
cp .env.example .env

# Edit .env with your credentials
```

### 3. Generate Your First Reel

```bash
# Generate video (saved locally)
python main.py --pdf "your_book.pdf"

# Generate and upload to Instagram
python main.py --pdf "your_book.pdf" --upload
```

---

## 📋 Setup Requirements

### Required Accounts (All Free)

1. **Instagram Business Account** - Convert your account to Business/Creator
2. **Facebook Page** - Create and link to Instagram
3. **Facebook Developer Account** - For Instagram Graph API access
4. **AWS Account** - For S3 video hosting (free tier available)
5. **Google Account** - For Gemini AI API

### Environment Variables

Configure these in your `.env` file:

```ini
# Instagram Graph API
INSTAGRAM_ACCESS_TOKEN=your_page_access_token
INSTAGRAM_ACCOUNT_ID=your_instagram_account_id

# AWS S3 (for video hosting)
AWS_ACCESS_KEY_ID=your_aws_key
AWS_SECRET_ACCESS_KEY=your_aws_secret
AWS_S3_BUCKET_NAME=your-bucket-name
AWS_S3_REGION=us-east-1

# AI Content Generation
GEMINI_API_KEY=your_gemini_key
```

**📖 Detailed setup instructions:** See [SETUP_GUIDE.md](SETUP_GUIDE.md)

---

## 📖 Usage

### Generate Reels

```bash
# Generate 1 reel (no upload)
python main.py --pdf "book.pdf"

# Generate and upload
python main.py --pdf "book.pdf" --upload

# Generate multiple reels
python main.py --pdf "book.pdf" --count 3 --upload
```

### Daily Automation

```bash
# Schedule daily at 9 AM
python scheduler.py --pdf "book.pdf" --time "09:00" --now
```

---

## 📁 Project Structure

```
insta/
├── main.py                  # Main automation script
├── instagram_uploader.py    # Instagram Graph API uploader
├── scheduler.py             # Daily automation scheduler
├── content_extractor.py     # PDF text extraction
├── content_generator.py     # AI script generation
├── media_generator.py       # Video/audio creation
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
├── README.md               # This file
├── SETUP_GUIDE.md          # Complete setup instructions
├── GETTING_STARTED.md      # Beginner's guide
├── QUICK_REFERENCE.md      # Command cheat sheet
├── output/                 # Generated videos
└── logs/                   # Execution logs
```

---

## 🎯 Why Instagram Graph API?

✅ **Official & Safe** - Meta-approved, zero ban risk  
✅ **Reliable** - Won't break with Instagram updates  
✅ **Feature-Rich** - Analytics, insights, scheduling  
✅ **Scalable** - 200 posts/day limit  
✅ **Professional** - Business-grade infrastructure  

---

## 💰 Cost

- **Instagram Graph API:** FREE
- **Gemini AI:** FREE (generous tier)
- **Edge TTS:** FREE
- **AWS S3:** ~$1-2/month (30 videos)

**Total: ~$1-2/month** 🎉

---

## 📚 Documentation

- **[GETTING_STARTED.md](GETTING_STARTED.md)** - 5-minute quick start
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Complete setup (1-2 hours)
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Daily usage cheat sheet

---

## 🐛 Troubleshooting

### Common Issues

**"Missing environment variables"**
- Check `.env` file is configured
- See SETUP_GUIDE.md Step 5

**"Failed to connect to Instagram"**
- Access token may be expired
- See SETUP_GUIDE.md Step 2.4

**"Failed to upload to S3"**
- Check AWS credentials
- See SETUP_GUIDE.md Step 3

**Check logs:** `logs/automation_*.log`

---

## 🎨 Customization

### Change Voice

Edit `.env`:
```ini
TTS_VOICE=en-US-JennyNeural  # Female
# TTS_VOICE=en-US-ChristopherNeural  # Male (default)
```

### Modify AI Prompts

Edit `content_generator.py` to customize script generation.

### Video Style

Edit `media_generator.py` to change colors, fonts, layouts.

---

## 📊 Example Workflow

```
1. Extract content from PDF
   ↓
2. Generate script with AI
   ↓
3. Create voiceover with TTS
   ↓
4. Produce video with overlays
   ↓
5. Upload to AWS S3
   ↓
6. Post to Instagram via Graph API
   ↓
7. ✅ Reel published!
```

---

## 🔒 Security

- Never commit `.env` file (already in `.gitignore`)
- Use Page access tokens (never expire)
- Keep AWS credentials secure
- Monitor API usage regularly

---

## 📈 Rate Limits

- **Instagram:** 200 posts/day
- **Recommended:** 1-5 posts/day
- **Default:** 1 post/day

---

## 🆘 Support

**Setup help:** [SETUP_GUIDE.md](SETUP_GUIDE.md)  
**Quick commands:** [QUICK_REFERENCE.md](QUICK_REFERENCE.md)  
**Logs:** Check `logs/` folder  

---

## 📝 License

This project is for educational purposes. Ensure you:
- Have rights to the PDF content
- Comply with Instagram's Terms of Service
- Follow copyright laws

---

## 🙏 Built With

- [Instagram Graph API](https://developers.facebook.com/docs/instagram-api)
- [Google Gemini](https://ai.google.dev/)
- [Edge TTS](https://github.com/rany2/edge-tts)
- [MoviePy](https://zulko.github.io/moviepy/)
- [AWS S3](https://aws.amazon.com/s3/)

---

**Made with ❤️ for automated content creators**

**Get started:** [GETTING_STARTED.md](GETTING_STARTED.md) → [SETUP_GUIDE.md](SETUP_GUIDE.md)
