# Ara - Sprint 1: Basic Discord Bot

## Local Testing

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Set environment variables**:
```bash
export DISCORD_BOT_TOKEN="your_token_here"
export ANTHROPIC_API_KEY="your_key_here"
```

Or create a `.env` file (copy from env_template.txt) and use:
```bash
pip install python-dotenv
```
Then add to top of ara_bot.py:
```python
from dotenv import load_dotenv
load_dotenv()
```

3. **Run the bot**:
```bash
python ara_bot.py
```

4. **Test**:
- Go to your Discord server
- @mention the bot: `@Ara what's the weather like?`
- Or DM the bot directly

---

## Deploy to Render

1. **Push code to GitHub**:
```bash
git init
git add .
git commit -m "Initial Ara bot"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

2. **Create Render Web Service**:
- Go to https://render.com
- New → Web Service
- Connect your GitHub repo
- Settings:
  - **Name**: ara-discord-bot
  - **Environment**: Python 3
  - **Build Command**: `pip install -r requirements.txt`
  - **Start Command**: `python ara_bot.py`

3. **Add Environment Variables** in Render dashboard:
- `DISCORD_BOT_TOKEN` = your Discord token
- `ANTHROPIC_API_KEY` = your Anthropic key

4. **Deploy** - Render will auto-deploy

5. **Verify**:
- Check Render logs for "Ara is now online"
- Test from your phone in Discord

---

## Deploy to Railway (Alternative)

1. Push to GitHub (same as above)

2. **Create Railway Project**:
- Go to https://railway.app
- New Project → Deploy from GitHub
- Select your repo

3. **Add Environment Variables**:
- `DISCORD_BOT_TOKEN`
- `ANTHROPIC_API_KEY`

4. **Configure**:
- Railway auto-detects Python
- Should auto-deploy

5. **Verify** in Railway logs

---

## Success Checklist

- [ ] Bot shows as online in Discord
- [ ] Responds to @mentions in server
- [ ] Responds to DMs
- [ ] Deployed to cloud (accessible from phone)
- [ ] Claude API calls working

---

## Troubleshooting

**Bot offline**: Check Render/Railway logs for errors

**No response**: 
- Verify bot has "Read Messages" permission in server
- Check Render logs for API errors

**API errors**: 
- Verify ANTHROPIC_API_KEY is correct
- Check API quota/billing

**Import errors**: 
- Verify requirements.txt deployed correctly
- Check build logs
