# ChatPoint - Quick Start Guide

## 🚀 Get Started in 3 Minutes!

### Step 1: Install Dependencies (1 minute)
```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database (30 seconds)
```bash
python init_db.py
```

### Step 3: Run the App (30 seconds)
```bash
python app.py
```

### Step 4: Open Browser
Go to: **http://localhost:5000**

---

## 📱 First Time Usage

### Create Your First Account
1. Click **"Register here"**
2. Fill in:
   - Name: Your Name
   - Email: your@email.com
   - Password: password123
3. Click **"Create Account"**
4. You'll be redirected to login

### Login
1. Enter your email and password
2. Click **"Login"**
3. You're in! 🎉

---

## 💬 Start Chatting

### Test with 2 Users

**Browser 1 (Chrome):**
1. Register as "Alice" (alice@test.com)
2. Login

**Browser 2 (Firefox or Incognito):**
1. Register as "Bob" (bob@test.com)
2. Login

**In Alice's Browser:**
1. Click on "Bob" in contacts list
2. Type a message
3. Click send ➤

**In Bob's Browser:**
1. Message appears instantly! ✨
2. Reply back

---

## ✨ Features to Try

### 1. Send Text Messages
- Type in the message box
- Press Enter or click ➤

### 2. Send Images
- Click 📎 (attach button)
- Select an image
- It uploads and sends automatically

### 3. See Online Status
- Green dot = User is online
- No dot = User is offline

### 4. Typing Indicator
- Start typing
- Other user sees "is typing..."

### 5. Search Users
- Use search box at top
- Find users by name or email

---

## 🎨 UI Overview

```
┌─────────────────────────────────────────────────────┐
│  👤 Your Name    [Online]              ⚙️  🚪      │
│  ┌─────────────────────────────────┐               │
│  │ 🔍 Search users...              │               │
│  └─────────────────────────────────┘               │
│  ┌─────────────────────────────────┐               │
│  │ 👤 Alice          ●              │               │
│  │    Last message...               │               │
│  ├─────────────────────────────────┤               │
│  │ 👤 Bob            ●              │               │
│  │    Hey there!                    │               │
│  └─────────────────────────────────┘               │
└─────────────────────────────────────────────────────┘
```

---

## 🛠️ Troubleshooting

### Problem: Port 5000 in use
**Solution:** Change port in app.py:
```python
socketio.run(app, port=8000)
```

### Problem: Module not found
**Solution:** Install dependencies:
```bash
pip install -r requirements.txt
```

### Problem: Database error
**Solution:** Recreate database:
```bash
rm database.db
python init_db.py
```

---

## 📂 Project Files

```
chatpoint-python/
├── app.py              ← Main application
├── init_db.py          ← Database setup
├── requirements.txt    ← Dependencies
├── templates/          ← HTML files
├── static/            ← CSS, JS, uploads
└── database.db        ← SQLite database
```

---

## 🎯 What You Can Do

✅ Register and login
✅ Send text messages
✅ Send images and files
✅ See who's online
✅ See typing indicators
✅ Search users
✅ View message history
✅ Real-time updates

---

## 📚 Learn More

- **Full Documentation**: See `PROJECT_DOCUMENTATION.md`
- **Installation Guide**: See `INSTALL.md`
- **README**: See `README.md`

---

## 🎓 For Students

### Understanding the Code

**Backend (Python):**
- `app.py` - Main server code
- Flask handles HTTP requests
- Socket.IO handles real-time messages
- SQLite stores data

**Frontend (HTML/CSS/JS):**
- `templates/` - HTML structure
- `static/css/` - Styling
- `static/js/` - Interactivity + WebSocket

### Key Concepts

1. **WebSocket**: Real-time bidirectional communication
2. **REST API**: HTTP endpoints for data
3. **Database**: Store users and messages
4. **Authentication**: Login/session management
5. **Responsive Design**: Works on all screens

---

## 🚀 Next Steps

1. ✅ Get it running
2. ✅ Test with 2 users
3. ✅ Explore the code
4. ✅ Customize the UI
5. ✅ Add new features

---

## 💡 Tips

- **Use 2 browsers** to test real-time chat
- **Check browser console** for errors (F12)
- **Check terminal** for server logs
- **Read the code** to understand how it works
- **Experiment** and break things (you can always reset!)

---

## 🎉 You're Ready!

Start chatting and exploring the code. Have fun! 💬

**Questions?** Check the documentation files or the code comments.

---

**ChatPoint** - Simple, Beautiful, Real-Time! ✨
