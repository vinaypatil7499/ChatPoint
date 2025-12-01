# ChatPoint - Real-Time Chat Application

A beautiful, modern real-time chat web application built with Python Flask and WebSockets.

## Features

- 🔐 User Authentication (Login/Register)
- 💬 Real-time messaging with WebSockets
- 👥 Online/Offline status
- 📝 Typing indicators
- 📁 File/Image sharing
- 🎨 Beautiful, responsive UI
- 📱 Mobile-friendly design
- ⚡ Fast and lightweight

## Technologies Used

### Frontend
- HTML5
- CSS3 (Modern, Glassmorphism design)
- JavaScript (Vanilla JS)
- WebSocket Client

### Backend
- Python 3.8+
- Flask
- Flask-SocketIO (WebSockets)
- Flask-Login (Authentication)
- Database: SQLite / MySQL / Oracle
- Werkzeug (Password hashing)

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- SQLite (included) OR MySQL Server (optional)

### Option A: Using SQLite (Simpler)

#### Step 1: Install Python dependencies
```bash
pip install -r requirements.txt
```

#### Step 2: Initialize the database
```bash
python init_db.py
```

#### Step 3: Run the application
```bash
python app.py
```

### Option B: Using MySQL (Production-Ready)

#### Step 1: Install MySQL Server
Download from: https://dev.mysql.com/downloads/

#### Step 2: Install Python dependencies
```bash
pip install -r requirements_mysql.txt
```

#### Step 3: Configure MySQL credentials
Edit `init_db_mysql.py` and `app_mysql.py` with your MySQL username and password.

#### Step 4: Initialize the database
```bash
python init_db_mysql.py
```

#### Step 5: Run the application
```bash
python app_mysql.py
```

**For detailed MySQL setup with MySQL Workbench, see [MYSQL_SETUP.md](MYSQL_SETUP.md)**

### Option C: Using Oracle Database (Enterprise)

#### Step 1: Install Oracle Database XE
Download from: https://www.oracle.com/database/technologies/xe-downloads.html

#### Step 2: Install Python dependencies
```bash
pip install -r requirements_oracle.txt
```

#### Step 3: Configure Oracle credentials
Edit `init_db_oracle.py` and `app_oracle.py` with your Oracle username and password.

#### Step 4: Initialize the database
```bash
python init_db_oracle.py
```

#### Step 5: Run the application
```bash
python app_oracle.py
```

**For detailed Oracle setup with SQL Developer, see [ORACLE_SETUP.md](ORACLE_SETUP.md)**

### Access the Application
Open your browser and go to:
```
http://localhost:5000
```

## Usage

1. **Register**: Create a new account with name, email, and password
2. **Login**: Sign in with your credentials
3. **Chat**: Select a user from the contacts list and start chatting
4. **Real-time**: Messages appear instantly with WebSocket connection
5. **Upload**: Share images and files in your conversations

## Project Structure

```
chatpoint-python/
├── app.py                      # Main Flask application (SQLite)
├── app_mysql.py                # Flask application (MySQL version)
├── init_db.py                  # SQLite database initialization
├── init_db_mysql.py            # MySQL database initialization
├── requirements.txt            # Python dependencies (SQLite)
├── requirements_mysql.txt      # Python dependencies (MySQL)
├── chatpoint_schema.sql        # MySQL schema for Workbench
├── database.db                 # SQLite database (created after init)
├── static/
│   ├── css/
│   │   ├── login.css          # Login page styles
│   │   ├── register.css       # Register page styles
│   │   └── chat.css           # Chat dashboard styles
│   ├── js/
│   │   ├── login.js           # Login functionality
│   │   ├── register.js        # Register functionality
│   │   └── chat.js            # Chat functionality + WebSocket
│   └── uploads/               # Uploaded files storage
├── templates/
│   ├── login.html             # Login page
│   ├── register.html          # Register page
│   └── chat.html              # Chat dashboard
└── Documentation/
    ├── MYSQL_SETUP.md         # MySQL setup guide
    ├── MYSQL_WORKBENCH_GUIDE.md  # Workbench tutorial
    └── SQLITE_VS_MYSQL.md     # Comparison guide
```

## Database Schema

### Users Table
```sql
- id (INTEGER PRIMARY KEY)
- name (TEXT)
- email (TEXT UNIQUE)
- password (TEXT - hashed)
- profile_image (TEXT)
- last_seen (TIMESTAMP)
- is_online (BOOLEAN)
```

### Messages Table
```sql
- id (INTEGER PRIMARY KEY)
- sender_id (INTEGER)
- receiver_id (INTEGER)
- message_text (TEXT)
- file_url (TEXT)
- timestamp (TIMESTAMP)
- is_read (BOOLEAN)
```

## API Endpoints

### Authentication
- `POST /register` - Register new user
- `POST /login` - Login user
- `GET /logout` - Logout user

### Chat
- `GET /chat` - Chat dashboard (requires login)
- `GET /api/users` - Get all users
- `GET /api/messages/<user_id>` - Get messages with specific user
- `POST /api/upload` - Upload file

### WebSocket Events
- `connect` - User connected
- `disconnect` - User disconnected
- `send_message` - Send message
- `receive_message` - Receive message
- `typing` - User typing indicator
- `user_online` - User came online
- `user_offline` - User went offline

## Features Explained

### Real-Time Messaging
Uses Flask-SocketIO for WebSocket connections, enabling instant message delivery without page refresh.

### Online Status
Tracks user online/offline status in real-time and displays it in the contacts list.

### Typing Indicator
Shows when the other user is typing a message.

### File Sharing
Supports image and file uploads with preview functionality.

### Responsive Design
Works seamlessly on desktop, tablet, and mobile devices.

## Security Features

- Password hashing with Werkzeug
- Session management with Flask-Login
- CSRF protection
- Secure file uploads
- SQL injection prevention

## Customization

### Change Colors
Edit the CSS variables in `static/css/chat.css`:
```css
:root {
    --primary-color: #667eea;
    --secondary-color: #764ba2;
}
```

### Change Port
Edit `app.py`:
```python
socketio.run(app, debug=True, port=5000)
```

## Troubleshooting

### Port already in use
```bash
# Find and kill the process
lsof -i :5000
kill -9 <PID>
```

### Database locked
```bash
# Remove and recreate database
rm database.db
python init_db.py
```

### Module not found
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

## Future Enhancements

- Group chat support
- Message encryption
- Voice/Video calls
- Message reactions
- Read receipts
- Search functionality
- User blocking
- Message deletion

## License

MIT License

## Author

ChatPoint Development Team

## Support

For issues and questions, please create an issue in the repository.
