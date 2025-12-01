# ChatPoint Installation Guide

## Quick Installation (5 Minutes)

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed.

Check your Python version:
```bash
python --version
# or
python3 --version
```

If you don't have Python, download it from: https://www.python.org/downloads/

### Step 2: Install Dependencies

Open terminal/command prompt in the `chatpoint-python` folder and run:

```bash
pip install -r requirements.txt
```

Or if you're using Python 3:
```bash
pip3 install -r requirements.txt
```

### Step 3: Initialize Database

```bash
python init_db.py
```

Or:
```bash
python3 init_db.py
```

You should see:
```
✅ Database initialized successfully!
📊 Tables created:
   - users
   - messages

🚀 You can now run: python app.py
```

### Step 4: Run the Application

```bash
python app.py
```

Or:
```bash
python3 app.py
```

You should see:
```
🚀 Starting ChatPoint server...
📡 Server running on http://localhost:5000
💬 Real-time chat enabled with WebSockets
```

### Step 5: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## First Time Usage

1. **Register**: Click "Register here" and create an account
2. **Login**: Sign in with your credentials
3. **Chat**: You'll see the chat dashboard

## Testing with Multiple Users

To test the real-time chat:

1. Open the app in one browser (e.g., Chrome)
2. Register and login as User 1
3. Open the app in another browser (e.g., Firefox) or incognito window
4. Register and login as User 2
5. Start chatting between the two users!

## Troubleshooting

### Port 5000 Already in Use

If you see an error about port 5000 being in use:

**Windows:**
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -i :5000
kill -9 <PID>
```

Or change the port in `app.py`:
```python
socketio.run(app, debug=True, host='0.0.0.0', port=8000)
```

### Module Not Found Error

If you get "ModuleNotFoundError":
```bash
pip install -r requirements.txt --upgrade
```

### Database Locked Error

If you get "database is locked":
```bash
# Delete and recreate database
rm database.db
python init_db.py
```

### Permission Denied (Mac/Linux)

If you get permission errors:
```bash
sudo pip3 install -r requirements.txt
```

Or use a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

## Virtual Environment (Recommended)

Using a virtual environment keeps dependencies isolated:

### Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Application
```bash
python app.py
```

### Deactivate
```bash
deactivate
```

## Production Deployment

For production deployment, you should:

1. **Change Secret Key** in `app.py`:
```python
app.config['SECRET_KEY'] = 'your-random-secret-key-here'
```

2. **Use Production Server** (Gunicorn):
```bash
pip install gunicorn
gunicorn --worker-class eventlet -w 1 app:app --bind 0.0.0.0:5000
```

3. **Use PostgreSQL/MySQL** instead of SQLite for better performance

4. **Enable HTTPS** with SSL certificate

5. **Set up Nginx** as reverse proxy

## System Requirements

- **Python**: 3.8 or higher
- **RAM**: 512 MB minimum
- **Disk**: 100 MB minimum
- **OS**: Windows, Mac, Linux

## Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Features Included

✅ User Registration & Login
✅ Real-time Messaging (WebSocket)
✅ Online/Offline Status
✅ Typing Indicators
✅ Image & File Sharing
✅ Message History
✅ Search Users
✅ Responsive Design
✅ Beautiful UI

## Default Test Accounts

After running the app, you can create test accounts:

**User 1:**
- Name: Alice
- Email: alice@test.com
- Password: password123

**User 2:**
- Name: Bob
- Email: bob@test.com
- Password: password123

## Support

If you encounter any issues:

1. Check the troubleshooting section above
2. Make sure all dependencies are installed
3. Check Python version (3.8+)
4. Try using a virtual environment
5. Check the terminal for error messages

## Next Steps

After installation:

1. Customize the UI colors in CSS files
2. Add more features (group chat, voice calls, etc.)
3. Deploy to a cloud server
4. Add database backups
5. Implement user profiles

Enjoy using ChatPoint! 💬
