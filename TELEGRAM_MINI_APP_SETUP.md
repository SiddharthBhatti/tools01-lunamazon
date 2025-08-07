# 🚀 Telegram Mini App Setup Guide

## Step 1: Deploy Your Website

### Option A: GitHub Pages (Recommended)
1. **Create GitHub Repository**
   - Go to [github.com](https://github.com) and create account
   - Click "New Repository" 
   - Name: `german-person-generator`
   - Make it **Public**
   - Check "Add a README file"

2. **Upload Files**
   - Upload `index.html` and `script.js` to your repository
   - You can drag & drop files directly on GitHub

3. **Enable GitHub Pages**
   - Go to repository **Settings**
   - Scroll to **"Pages"** section
   - Source: **Deploy from branch**
   - Branch: **main**
   - Click **Save**

4. **Get Your URL**
   - Your site will be live at: `https://yourusername.github.io/german-person-generator`
   - Wait 5-10 minutes for deployment

### Option B: Netlify (Alternative)
1. Go to [netlify.com](https://netlify.com) and sign up
2. Drag your project folder to Netlify
3. Get your live URL (e.g., `https://amazing-name-123456.netlify.app`)

## Step 2: Update Bot Configuration

1. **Edit `bot.py`**
   - Find line 16: `WEB_APP_URL = "https://yourusername.github.io/german-person-generator"`
   - Replace with your actual URL from Step 1

2. **Add Your Bot Token**
   - Edit `config.py`
   - Replace `"YOUR_TELEGRAM_BOT_TOKEN_HERE"` with your actual bot token

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Run Your Bot

```bash
python bot.py
```

## Step 5: Test Your Telegram Mini App

1. **Message your bot** on Telegram
2. **Send `/start`** command
3. **Click "🇩🇪 Open Generator App"** button
4. **Your website opens inside Telegram!**

## 🎯 Features Your Users Will Get

### In Telegram Chat:
- `/start` - Shows welcome with Web App button
- `/webapp` - Direct Web App access
- `/generate` - Generate in chat
- **Menu Button** - Persistent Web App access

### In Web App (Inside Telegram):
- **Telegram Theme Integration** - Matches user's Telegram theme
- **Haptic Feedback** - Vibration on interactions
- **Click-to-Copy** - Tap any value to copy
- **Main Button** - Generate button at bottom
- **User Personalization** - Shows user's first name
- **Back Button** - Close the app

## 🔧 Advanced Features

### Send Data Back to Chat
The Web App can send generated data back to the chat. Users can:
1. Generate person in Web App
2. Data automatically appears in chat
3. Easy sharing and saving

### Menu Button
Your bot will have a persistent menu button that opens the Web App directly.

## 📱 User Experience

1. **User opens Telegram**
2. **Messages your bot**
3. **Clicks Web App button**
4. **Your website opens inside Telegram**
5. **Generates German person details**
6. **Clicks values to copy them**
7. **Uses Telegram's native features**

## 🎮 Examples of Similar Apps

- @wallet - Crypto wallet
- @gamebot - Games in Telegram  
- @shopbot - Shopping interfaces
- Survey and form bots

## 🚨 Important Notes

1. **HTTPS Required** - Web Apps must be served over HTTPS
2. **Public Repository** - GitHub Pages requires public repo for free tier
3. **URL Update** - Always update `WEB_APP_URL` in `bot.py`
4. **Bot Token** - Keep your bot token secure

## 🎉 You're Done!

Your German Fake Person Generator is now a full Telegram Mini App! Users can:
- Access it directly from Telegram
- Use it without leaving the app
- Enjoy native Telegram integration
- Copy data with haptic feedback
- Experience your app in Telegram's theme

The app works both as a standalone website AND as a Telegram Mini App!
