# ChatPoint - Complete Project Documentation

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Technologies Used](#technologies-used)
3. [Features](#features)
4. [Architecture](#architecture)
5. [Database Schema](#database-schema)
6. [API Endpoints](#api-endpoints)
7. [WebSocket Events](#websocket-events)
8. [File Structure](#file-structure)
9. [Code Explanation](#code-explanation)
10. [Security Features](#security-features)

---

## 🎯 Project Overview

**ChatPoint** is a modern, real-time chat web application built for PG/MCA level students. It demonstrates:
- Full-stack web development
- Real-time communication with WebSockets
- User authentication and session management
- Database design and operations
- Responsive UI/UX design
- File upload handling

### Key Highlights
- **Simple & Clean**: Easy to understand codebase
- **Beautiful UI**: Modern glassmorphism design
- **Real-time**: Instant message delivery
- **Responsive**: Works on all devices
- **Secure**: Password hashing and session management

---

## 🛠️ Technologies Used

### Backend
- **Python 3.8+**: Programming language
- **Flask**: Web framework
- **Flask-SocketIO**: WebSocket support for real-time communication
- **Flask-Login**: User session management
- **SQLite**: Database (can be upgraded to MySQL/PostgreSQL)
- **Werkzeug**: Password hashing and security

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling with modern features (gradients, animations, flexbox)
- **JavaScript (Vanilla)**: Dynamic behavior
- **Socket.IO Client**: WebSocket client library

### Additional Libraries
- **eventlet**: Async networking library for Flask-SocketIO
- **python-socketio**: Socket.IO server implementation

---

## ✨ Features

### 1. User Authentication
- ✅ User registration with name, email, password
- ✅ Secure login with password hashing
- ✅ Session management with Flask-Login
- ✅ Logout functionality

### 2. Real-Time Messaging
- ✅ Instant message delivery via WebSocket
- ✅ Message history persistence
- ✅ Timestamp for each message
- ✅ Sent/Received message bubbles

### 3. User Presence
- ✅ Online/Offline status tracking
- ✅ Last seen timestamp
- ✅ Real-time status updates
- ✅ Online badge indicator

### 4. Typing Indicator
- ✅ Shows when other user is typing
- ✅ Automatic timeout after 1 second
- ✅ Real-time indicator updates

### 5. File Sharing
- ✅ Image upload and preview
- ✅ File upload (documents, videos)
- ✅ Image modal viewer
- ✅ File size validation (16MB max)

### 6. User Interface
- ✅ Beautiful gradient design
- ✅ Smooth animations
- ✅ Responsive layout (mobile-friendly)
- ✅ Search users functionality
- ✅ Contact list with avatars
- ✅ Empty state design

---

## 🏗️ Architecture

### System Architecture

```
┌─────────────────────────────────────────┐
│         Client (Browser)                 │
│  ┌──────────────┐  ┌──────────────┐    │
│  │   HTML/CSS   │  │  JavaScript  │    │
│  │   (UI)       │  │  (Logic)     │    │
│  └──────────────┘  └──────────────┘    │
│         │                  │             │
│         │                  │             │
│    HTTP Requests      WebSocket          │
└─────────┼──────────────────┼─────────────┘
          │                  │
          ▼                  ▼
┌─────────────────────────────────────────┐
│         Flask Application                │
│  ┌──────────────┐  ┌──────────────┐    │
│  │   Routes     │  │  SocketIO    │    │
│  │   (REST API) │  │  (WebSocket) │    │
│  └──────────────┘  └──────────────┘    │
│         │                  │             │
│         └──────────┬───────┘             │
│                    │                     │
│         ┌──────────▼──────────┐         │
│         │   Business Logic    │         │
│         │   (Controllers)     │         │
│         └──────────┬──────────┘         │
└────────────────────┼─────────────────────┘
                     │
                     ▼
          ┌──────────────────┐
          │   SQLite DB      │
          │  ┌────────────┐  │
          │  │   users    │  │
          │  │  messages  │  │
          │  └────────────┘  │
          └──────────────────┘
```

### Request Flow

1. **User Registration/Login**:
   - Client sends POST request to `/api/register` or `/api/login`
   - Server validates data and hashes password
   - Creates session and returns success

2. **Loading Chat**:
   - Client requests `/chat` (requires login)
   - Server renders chat.html with user data
   - Client loads users via `/api/users`
   - Client establishes WebSocket connection

3. **Sending Message**:
   - User types message and clicks send
   - Client emits `send_message` via WebSocket
   - Server saves to database
   - Server broadcasts to receiver
   - Both clients display message

---

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,              -- Hashed with Werkzeug
    profile_image TEXT DEFAULT 'default.png',
    last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_online BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Fields Explanation:**
- `id`: Unique user identifier
- `name`: User's display name
- `email`: Login email (unique)
- `password`: Hashed password (never stored in plain text)
- `profile_image`: Profile picture filename
- `last_seen`: Last activity timestamp
- `is_online`: Current online status (0=offline, 1=online)
- `created_at`: Account creation date

### Messages Table
```sql
CREATE TABLE messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sender_id INTEGER NOT NULL,
    receiver_id INTEGER NOT NULL,
    message_text TEXT,
    file_url TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN DEFAULT 0,
    FOREIGN KEY (sender_id) REFERENCES users (id),
    FOREIGN KEY (receiver_id) REFERENCES users (id)
);
```

**Fields Explanation:**
- `id`: Unique message identifier
- `sender_id`: User who sent the message
- `receiver_id`: User who receives the message
- `message_text`: Text content (can be NULL if only file)
- `file_url`: Uploaded file path (can be NULL if only text)
- `timestamp`: When message was sent
- `is_read`: Read status (0=unread, 1=read)

### Indexes
```sql
CREATE INDEX idx_messages_sender ON messages(sender_id);
CREATE INDEX idx_messages_receiver ON messages(receiver_id);
CREATE INDEX idx_messages_timestamp ON messages(timestamp DESC);
```

**Purpose**: Speed up queries for fetching messages

---

## 🔌 API Endpoints

### Authentication Endpoints

#### 1. Register User
```http
POST /api/register
Content-Type: application/json

{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123"
}

Response:
{
    "success": true,
    "message": "Registration successful"
}
```

#### 2. Login User
```http
POST /api/login
Content-Type: application/json

{
    "email": "john@example.com",
    "password": "password123"
}

Response:
{
    "success": true,
    "message": "Login successful"
}
```

### Chat Endpoints

#### 3. Get All Users
```http
GET /api/users
Authorization: Required (session)

Response:
{
    "success": true,
    "users": [
        {
            "id": 2,
            "name": "Jane Doe",
            "email": "jane@example.com",
            "profile_image": "default.png",
            "is_online": true,
            "last_seen": "2024-01-15 10:30:00"
        }
    ]
}
```

#### 4. Get Messages with User
```http
GET /api/messages/<user_id>
Authorization: Required (session)

Response:
{
    "success": true,
    "messages": [
        {
            "id": 1,
            "sender_id": 1,
            "receiver_id": 2,
            "message_text": "Hello!",
            "file_url": null,
            "timestamp": "2024-01-15 10:30:00",
            "is_read": true
        }
    ]
}
```

#### 5. Upload File
```http
POST /api/upload
Content-Type: multipart/form-data
Authorization: Required (session)

Form Data:
- file: <binary>

Response:
{
    "success": true,
    "file_url": "/static/uploads/20240115_103000_image.jpg"
}
```

### Page Routes

```http
GET /              → Redirect to /login or /chat
GET /login         → Login page
GET /register      → Registration page
GET /chat          → Chat dashboard (requires login)
GET /logout        → Logout and redirect to login
```

---

## 🔄 WebSocket Events

### Client → Server Events

#### 1. Connect
```javascript
socket.on('connect', () => {
    // Automatically triggered on connection
    // Server updates user status to online
});
```

#### 2. Send Message
```javascript
socket.emit('send_message', {
    receiver_id: 2,
    message_text: "Hello!",
    file_url: null
});
```

#### 3. Typing Indicator
```javascript
socket.emit('typing', {
    receiver_id: 2,
    is_typing: true  // or false
});
```

#### 4. Disconnect
```javascript
socket.on('disconnect', () => {
    // Automatically triggered on disconnect
    // Server updates user status to offline
});
```

### Server → Client Events

#### 1. Receive Message
```javascript
socket.on('receive_message', (data) => {
    // data = {
    //     id: 1,
    //     sender_id: 2,
    //     sender_name: "Jane",
    //     receiver_id: 1,
    //     message_text: "Hello!",
    //     file_url: null,
    //     timestamp: "2024-01-15 10:30:00"
    // }
});
```

#### 2. User Online
```javascript
socket.on('user_online', (data) => {
    // data = {
    //     user_id: 2,
    //     name: "Jane"
    // }
});
```

#### 3. User Offline
```javascript
socket.on('user_offline', (data) => {
    // data = {
    //     user_id: 2,
    //     name: "Jane",
    //     last_seen: "2024-01-15 10:30:00"
    // }
});
```

#### 4. User Typing
```javascript
socket.on('user_typing', (data) => {
    // data = {
    //     user_id: 2,
    //     name: "Jane",
    //     receiver_id: 1,
    //     is_typing: true
    // }
});
```

---

## 📁 File Structure

```
chatpoint-python/
│
├── app.py                      # Main Flask application
├── init_db.py                  # Database initialization script
├── requirements.txt            # Python dependencies
├── database.db                 # SQLite database (created after init)
│
├── templates/                  # HTML templates
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   └── chat.html              # Chat dashboard
│
├── static/                     # Static files
│   ├── css/
│   │   ├── login.css          # Login page styles
│   │   ├── register.css       # Register page styles
│   │   └── chat.css           # Chat dashboard styles
│   │
│   ├── js/
│   │   ├── login.js           # Login functionality
│   │   ├── register.js        # Register functionality
│   │   └── chat.js            # Chat + WebSocket logic
│   │
│   └── uploads/               # Uploaded files storage
│
├── README.md                   # Project overview
├── INSTALL.md                  # Installation guide
├── PROJECT_DOCUMENTATION.md    # This file
├── run.bat                     # Windows run script
└── run.sh                      # Mac/Linux run script
```

---

## 💻 Code Explanation

### Backend (app.py)

#### 1. Flask Setup
```python
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")
```
- Creates Flask app
- Sets secret key for sessions
- Initializes Socket.IO for WebSocket

#### 2. User Authentication
```python
@app.route('/api/login', methods=['POST'])
def api_login():
    # Get credentials
    email = data.get('email')
    password = data.get('password')
    
    # Find user in database
    user_data = cursor.fetchone()
    
    # Verify password
    if check_password_hash(user_data['password'], password):
        # Create session
        login_user(user)
        return jsonify({'success': True})
```

#### 3. WebSocket Message Handling
```python
@socketio.on('send_message')
def handle_send_message(data):
    # Save to database
    cursor.execute('INSERT INTO messages ...')
    
    # Broadcast to receiver
    emit('receive_message', message_data, broadcast=True)
```

### Frontend (chat.js)

#### 1. Socket.IO Connection
```javascript
const socket = io();

socket.on('connect', () => {
    console.log('Connected to server');
});
```

#### 2. Sending Messages
```javascript
function sendMessage() {
    const text = messageInput.value.trim();
    
    socket.emit('send_message', {
        receiver_id: currentChatUser.id,
        message_text: text,
        file_url: null
    });
}
```

#### 3. Receiving Messages
```javascript
socket.on('receive_message', (data) => {
    displayMessage(data);
    scrollToBottom();
});
```

---

## 🔒 Security Features

### 1. Password Security
- **Hashing**: Passwords are hashed using Werkzeug's `generate_password_hash()`
- **Never Stored Plain**: Original passwords are never stored
- **Salt**: Automatic salt generation for each password

### 2. Session Management
- **Flask-Login**: Secure session handling
- **Session Cookies**: HTTP-only cookies
- **Login Required**: Protected routes with `@login_required`

### 3. Input Validation
- **Email Validation**: Checks email format
- **Password Length**: Minimum 6 characters
- **SQL Injection**: Parameterized queries prevent injection
- **File Upload**: File type and size validation

### 4. XSS Protection
- **Template Escaping**: Flask automatically escapes HTML
- **Content Security**: Proper content type headers

---

## 🎓 Learning Outcomes

Students will learn:

1. **Full-Stack Development**: Frontend + Backend integration
2. **Real-Time Communication**: WebSocket implementation
3. **Database Design**: Schema design and queries
4. **User Authentication**: Session management and security
5. **RESTful APIs**: API design and implementation
6. **Responsive Design**: Mobile-first CSS
7. **JavaScript**: DOM manipulation and async operations
8. **Python**: Flask framework and libraries

---

## 🚀 Future Enhancements

Possible additions:
- Group chat functionality
- Message encryption
- Voice/Video calls
- Message reactions (emoji)
- Read receipts
- User profiles with bio
- Search messages
- Delete messages
- Edit messages
- User blocking
- Admin panel

---

## 📝 Assignment Ideas

For students:

1. **Add Group Chat**: Implement multi-user chat rooms
2. **Add Emojis**: Integrate emoji picker
3. **Add Notifications**: Browser notifications for new messages
4. **Add Search**: Search through message history
5. **Add Themes**: Dark mode toggle
6. **Add Profile**: User profile page with edit functionality
7. **Add Status**: User status messages
8. **Add Media Gallery**: View all shared media
9. **Add Message Reactions**: Like/love messages
10. **Add Voice Messages**: Record and send audio

---

## 📚 References

- Flask Documentation: https://flask.palletsprojects.com/
- Socket.IO Documentation: https://socket.io/docs/
- Flask-SocketIO: https://flask-socketio.readthedocs.io/
- SQLite Documentation: https://www.sqlite.org/docs.html
- MDN Web Docs: https://developer.mozilla.org/

---

**ChatPoint** - A complete real-time chat application for learning! 💬
