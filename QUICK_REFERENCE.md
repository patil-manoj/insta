# 📌 Quick Reference - Instagram Reels Automation

**One-page cheat sheet for daily use**

---

## 🚀 Common Commands

### Generate Reels

```bash
# Generate 1 reel (saved locally, no upload)
python main_clean.py --pdf "your_book.pdf"

# Generate and upload 1 reel
python main_clean.py --pdf "your_book.pdf" --upload

# Generate 3 reels
python main_clean.py --pdf "your_book.pdf" --count 3

# Generate and upload 3 reels
python main_clean.py --pdf "your_book.pdf" --count 3 --upload
```

### Daily Automation

```bash
# Run daily at 9 AM (test now first)
python scheduler_clean.py --pdf "your_book.pdf" --time "09:00" --now

# Run daily at 6 PM (wait for scheduled time)
python scheduler_clean.py --pdf "your_book.pdf" --time "18:00"
```

### Testing

```bash
# Test Instagram connection
python instagram_uploader.py

# Test AI generation
python content_generator.py

# Test video creation only
python main_clean.py --pdf "test.pdf"
```

---

## 📁 File Locations

| What | Where |
|------|-------|
| **Generated videos** | `output/reel_*.mp4` |
| **Logs** | `logs/automation_*.log` |
| **Configuration** | `.env` |
| **Source PDFs** | Root directory or specify path |

---

## 🔧 Configuration (.env)

```ini
# Instagram (from Facebook App)
INSTAGRAM_ACCESS_TOKEN=your_page_token
INSTAGRAM_ACCOUNT_ID=your_account_id

# AWS S3 (for video hosting)
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_S3_BUCKET_NAME=your-bucket
AWS_S3_REGION=us-east-1

# AI (from Google)
GEMINI_API_KEY=your_gemini_key
```

---

## 🐛 Quick Troubleshooting

| Error | Quick Fix |
|-------|-----------|
| "Missing environment variables" | Check `.env` file is configured |
| "Failed to connect to Instagram" | Token expired → regenerate in Facebook |
| "Failed to upload to S3" | Check AWS credentials in `.env` |
| "Video URL not accessible" | Verify S3 bucket is public |
| "GEMINI_API_KEY not found" | Add key to `.env` |

**Detailed help:** See `SETUP_GUIDE.md`

---

## 📊 Monitoring

### Check Logs

```bash
# View today's log
cat logs/automation_$(date +%Y%m%d).log

# Watch live (Windows PowerShell)
Get-Content logs/automation_$(Get-Date -Format "yyyyMMdd").log -Wait

# Watch live (Linux/Mac)
tail -f logs/automation_$(date +%Y%m%d).log
```

### Get Analytics

```python
from instagram_uploader import InstagramUploader

uploader = InstagramUploader()
insights = uploader.get_media_insights("MEDIA_ID")
print(insights)  # impressions, reach, views, likes, etc.
```

---

## ⏰ Scheduling

### Windows Task Scheduler

1. Open Task Scheduler
2. Create Basic Task
3. Trigger: Daily at your time
4. Action: Start program
   - Program: `python`
   - Arguments: `main_clean.py --pdf "book.pdf" --upload`
   - Start in: `C:\path\to\insta`

### Linux/Mac Cron

```bash
# Edit crontab
crontab -e

# Add line (daily at 9 AM)
0 9 * * * cd /path/to/insta && python main_clean.py --pdf "book.pdf" --upload
```

---

## 🎨 Customization

### Change Voice

Edit `.env`:
```ini
TTS_VOICE=en-US-JennyNeural  # Female
# TTS_VOICE=en-US-ChristopherNeural  # Male (default)
# TTS_VOICE=en-GB-RyanNeural  # British
```

### Change Video Quality

Edit `.env`:
```ini
VIDEO_BITRATE=8000k  # Default
# VIDEO_BITRATE=12000k  # Higher quality
# VIDEO_BITRATE=5000k  # Lower size
```

### Modify Prompts

Edit `content_generator.py` line 18-33 to change AI prompts.

---

## 📈 Rate Limits

| Limit | Value |
|-------|-------|
| **Posts per day** | 200 (Instagram) |
| **Recommended** | 1-5 per day |
| **Our default** | 1 per day |

---

## 💰 Costs

| Service | Monthly Cost |
|---------|--------------|
| Instagram API | FREE |
| Gemini AI | FREE |
| Edge TTS | FREE |
| AWS S3 | ~$1-2 |
| **Total** | **~$1-2** |

---

## 🔗 Quick Links

- **Setup Guide:** `SETUP_GUIDE.md`
- **Full README:** `README_NEW.md`
- **Migration:** `MIGRATION_GUIDE.md`
- **Instagram API Docs:** https://developers.facebook.com/docs/instagram-api
- **AWS S3 Docs:** https://docs.aws.amazon.com/s3/
- **Gemini API:** https://ai.google.dev/docs

---

## 🆘 Emergency Commands

### Stop Scheduler

```bash
# Press Ctrl+C in terminal
# Or kill process:
pkill -f scheduler_clean.py  # Linux/Mac
taskkill /F /IM python.exe   # Windows (kills all Python)
```

### Delete All Generated Videos

```bash
rm output/*.mp4  # Linux/Mac
del output\*.mp4  # Windows
```

### Reset Everything

```bash
# Backup first!
cp .env .env.backup

# Clear outputs
rm -rf output/*
rm -rf logs/*

# Reinstall
pip install -r requirements_new.txt --force-reinstall
```

---

## ✅ Daily Checklist

- [ ] Check logs for errors: `logs/automation_*.log`
- [ ] Verify video uploaded: Check Instagram profile
- [ ] Monitor S3 usage: AWS Console
- [ ] Check analytics: Instagram Insights
- [ ] Ensure scheduler running: Check process

---

## 🎯 Best Practices

1. **Test before scheduling**
   ```bash
   python main_clean.py --pdf "book.pdf" --upload
   ```

2. **Monitor first week daily**
   - Check logs
   - Verify uploads
   - Watch for errors

3. **Rotate content**
   - Use different PDFs
   - Change books monthly
   - Vary posting times

4. **Backup regularly**
   ```bash
   cp .env .env.backup
   cp -r output output_backup
   ```

5. **Update tokens**
   - Check token validity monthly
   - Regenerate if issues
   - Use Page tokens (never expire)

---

## 📞 Support

**First steps:**
1. Check logs in `logs/`
2. Review error in `SETUP_GUIDE.md`
3. Verify `.env` configuration
4. Test components individually

**Documentation:**
- Setup: `SETUP_GUIDE.md`
- Usage: `README_NEW.md`
- Migration: `MIGRATION_GUIDE.md`

---

**Keep this file handy for quick reference! 📌**
