# 🚀 Getting Started - 5 Minute Quick Start

**New to this project? Start here!**

---

## 🎯 What This Does

Automatically creates and uploads Instagram Reels from PDF books:

1. 📖 Reads your PDF book
2. 🤖 Generates engaging scripts with AI
3. 🎤 Creates voiceovers
4. 🎬 Makes professional videos
5. 📱 Uploads to Instagram

**All automatically, every day!**

---

## ⚡ Quick Start (5 Minutes)

### Step 1: Check What You Have

Do you have:
- [ ] Python installed? (Check: `python --version`)
- [ ] Instagram account?
- [ ] PDF book to use?

**Yes to all?** Continue!  
**No?** See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed help.

### Step 2: Install

```bash
# Install required packages
pip install -r requirements_new.txt
```

### Step 3: Configure

```bash
# Copy the template
cp .env.example.new .env

# Edit .env with your credentials
# (See SETUP_GUIDE.md for how to get them)
```

### Step 4: Test

```bash
# Generate a test video (no upload)
python main_clean.py --pdf "test_book.pdf"

# Check output/ folder for the video!
```

**Video created?** ✅ You're ready!

---

## 🎓 Full Setup (1-2 Hours)

For automatic Instagram uploads, you need:

### Required Accounts (All Free)

1. **Instagram Business Account**
   - Convert your Instagram to Business
   - Takes 5 minutes
   - [How to convert](https://help.instagram.com/502981923235522)

2. **Facebook Page**
   - Create a Facebook Page
   - Link to your Instagram
   - Takes 5 minutes
   - [Create page](https://facebook.com/pages/create)

3. **Facebook Developer Account**
   - Create app for Instagram API
   - Get access token
   - Takes 30 minutes
   - [Developer portal](https://developers.facebook.com/)

4. **AWS Account**
   - For video hosting (S3)
   - Free tier available
   - Takes 30 minutes
   - [Sign up](https://aws.amazon.com/)

5. **Google Account**
   - For Gemini AI API
   - Free tier available
   - Takes 5 minutes
   - [Get API key](https://makersuite.google.com/app/apikey)

### Step-by-Step Guide

**Follow:** [SETUP_GUIDE.md](SETUP_GUIDE.md)

It walks you through:
- ✅ Every account setup
- ✅ Getting all credentials
- ✅ Configuring everything
- ✅ Testing the system

**Time:** 1-2 hours (one-time)  
**Result:** Automated Instagram posting forever!

---

## 📖 Documentation Guide

**Confused where to start?** Here's what to read:

### 1. First Time Setup
👉 **[SETUP_GUIDE.md](SETUP_GUIDE.md)**
- Complete setup instructions
- Step-by-step for all services
- Screenshots and examples

### 2. Daily Usage
👉 **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)**
- Common commands
- Quick troubleshooting
- One-page cheat sheet

### 3. Full Documentation
👉 **[README_NEW.md](README_NEW.md)**
- Complete feature list
- Advanced usage
- Customization options

### 4. Migrating from Old Code?
👉 **[MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)**
- Transition instructions
- What changed and why
- Step-by-step migration

### 5. What Changed?
👉 **[REFACTORING_SUMMARY.md](REFACTORING_SUMMARY.md)**
- Overview of refactoring
- New vs old files
- Benefits achieved

---

## 🎬 Usage Examples

### Generate Video Only (No Upload)

```bash
python main_clean.py --pdf "atomic_habits.pdf"
```

**Result:** Video saved to `output/` folder

### Generate and Upload

```bash
python main_clean.py --pdf "atomic_habits.pdf" --upload
```

**Result:** Video uploaded to Instagram!

### Generate Multiple Videos

```bash
python main_clean.py --pdf "atomic_habits.pdf" --count 3
```

**Result:** 3 videos saved to `output/` folder

### Daily Automation

```bash
python scheduler_clean.py --pdf "atomic_habits.pdf" --time "09:00" --now
```

**Result:** Runs daily at 9 AM, posts automatically!

---

## 🐛 Common Issues

### "Missing environment variables"

**Problem:** `.env` file not configured  
**Solution:** Copy `.env.example.new` to `.env` and fill in values  
**Help:** See [SETUP_GUIDE.md](SETUP_GUIDE.md) Step 5

### "GEMINI_API_KEY not found"

**Problem:** No AI API key  
**Solution:** Get free key from [Google AI Studio](https://makersuite.google.com/app/apikey)  
**Help:** See [SETUP_GUIDE.md](SETUP_GUIDE.md) Step 4

### "Failed to connect to Instagram"

**Problem:** Instagram not configured  
**Solution:** Complete Instagram Graph API setup  
**Help:** See [SETUP_GUIDE.md](SETUP_GUIDE.md) Steps 1-2

### "Failed to upload to S3"

**Problem:** AWS not configured  
**Solution:** Set up AWS S3 bucket  
**Help:** See [SETUP_GUIDE.md](SETUP_GUIDE.md) Step 3

### Video created but not uploading?

**Problem:** Missing `--upload` flag  
**Solution:** Add `--upload` to command:
```bash
python main_clean.py --pdf "book.pdf" --upload
```

---

## 💡 Pro Tips

### Start Simple

1. **First:** Generate videos locally (no upload)
   ```bash
   python main_clean.py --pdf "book.pdf"
   ```

2. **Then:** Upload manually to test
   - Transfer video to phone
   - Post to Instagram manually

3. **Finally:** Set up automation
   - Complete full setup
   - Use `--upload` flag
   - Schedule daily posts

### Test Everything

```bash
# Test Instagram connection
python instagram_uploader.py

# Test video generation
python main_clean.py --pdf "test_book.pdf"

# Test full workflow
python main_clean.py --pdf "test_book.pdf" --upload
```

### Monitor Logs

```bash
# Check logs for errors
cat logs/automation_*.log

# Or on Windows
type logs\automation_*.log
```

---

## 🎯 Success Checklist

- [ ] Python installed
- [ ] Dependencies installed (`pip install -r requirements_new.txt`)
- [ ] `.env` file configured
- [ ] Test video generated successfully
- [ ] Instagram connection verified (if uploading)
- [ ] AWS S3 configured (if uploading)
- [ ] First video uploaded to Instagram
- [ ] Daily scheduler running (optional)

---

## 📞 Need Help?

### Quick Answers

- **Setup questions?** → [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Usage questions?** → [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- **Error messages?** → Check `logs/` folder
- **API issues?** → [SETUP_GUIDE.md](SETUP_GUIDE.md) Troubleshooting section

### Documentation

| Question | Document |
|----------|----------|
| How do I set up? | [SETUP_GUIDE.md](SETUP_GUIDE.md) |
| How do I use it? | [QUICK_REFERENCE.md](QUICK_REFERENCE.md) |
| What can it do? | [README_NEW.md](README_NEW.md) |
| How do I migrate? | [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) |
| What changed? | [REFACTORING_SUMMARY.md](REFACTORING_SUMMARY.md) |

---

## 🚀 Next Steps

### Beginner Path

1. ✅ Read this guide (you're here!)
2. → Install dependencies
3. → Generate first video (no upload)
4. → Read [SETUP_GUIDE.md](SETUP_GUIDE.md)
5. → Complete full setup
6. → Upload first video
7. → Set up automation
8. → Enjoy! 🎉

### Advanced Path

1. ✅ Read this guide
2. → Read [SETUP_GUIDE.md](SETUP_GUIDE.md)
3. → Complete all setups in parallel
4. → Test full workflow
5. → Set up automation
6. → Customize (see [README_NEW.md](README_NEW.md))
7. → Scale (multiple accounts, books)

---

## 🎉 You're Ready!

**Next:** Open [SETUP_GUIDE.md](SETUP_GUIDE.md) and follow the steps!

**Time investment:** 1-2 hours setup  
**Result:** Automated Instagram reels forever  
**Cost:** ~$1-2/month  
**Risk:** Zero (official API)  

**Let's go! 🚀**
