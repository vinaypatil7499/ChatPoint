from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_socketio import SocketIO, emit, join_room, leave_room
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import cx_Oracle
import os
from datetime import datetime
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Oracle Database Configuration
ORACLE_CONFIG = {
    'user': 'chatpoint',           # Change to your Oracle username
    'password': 'chatpoint123',    # Change to your Oracle password
    'dsn': 'localhost:1521/XE',    # Change to your Oracle DSN (host:port/service_name)
    'encoding': 'UTF-8'
}

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize SocketIO
socketio = SocketIO(app, cors_allowed_origins="*")

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, id, name, email, profile_image):
        self.id = id
        self.name = name
        self.email = email
        self.profile_image = profile_image

# Database helper functions
def get_db():
    """Get Oracle database connection"""
    return cx_Oracle.connect(**ORACLE_CONFIG)

def dict_factory(cursor, row):
    """Convert Oracle row to dictionary"""
    columns = [col[0].lower() for col in cursor.description]
    return dict(zip(columns, row))

@login_manager.user_loader
def load_user(user_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = :id', {'id': user_id})
    columns = [col[0].lower() for col in cursor.description]
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if row:
        user_data = dict(zip(columns, row))
        return User(user_data['id'], user_data['name'], user_data['email'], user_data['profile_image'])
    return None

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('chat'))
    return redirect(url_for('login'))

@app.route('/login')
def login():
    if current_user.is_authenticated:
        return redirect(url_for('chat'))
    return render_template('login.html')

@app.route('/register')
def register():
    if current_user.is_authenticated:
        return redirect(url_for('chat'))
    return render_template('register.html')

@app.route('/chat')
@login_required
def chat():
    return render_template('chat.html', user=current_user)

@app.route('/logout')
@login_required
def logout():
    # Update user status to offline
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET is_online = 0, last_seen = :last_seen WHERE id = :id',
                   {'last_seen': datetime.now(), 'id': current_user.id})
    conn.commit()
    cursor.close()
    conn.close()
    
    logout_user()
    return redirect(url_for('login'))

# API Routes
@app.route('/api/register', methods=['POST'])
def api_register():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    
    if not name or not email or not password:
        return jsonify({'success': False, 'message': 'All fields are required'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if email already exists
    cursor.execute('SELECT * FROM users WHERE email = :email', {'email': email})
    if cursor.fetchone():
        cursor.close()
        conn.close()
        return jsonify({'success': False, 'message': 'Email already registered'}), 400
    
    # Hash password and create user
    hashed_password = generate_password_hash(password)
    cursor.execute('''
        INSERT INTO users (name, email, password) 
        VALUES (:name, :email, :password)
    ''', {'name': name, 'email': email, 'password': hashed_password})
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Registration successful'})

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({'success': False, 'message': 'Email and password required'}), 400
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE email = :email', {'email': email})
    columns = [col[0].lower() for col in cursor.description]
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if not row:
        return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
    
    user_data = dict(zip(columns, row))
    
    if not check_password_hash(user_data['password'], password):
        return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
    
    user = User(user_data['id'], user_data['name'], user_data['email'], user_data['profile_image'])
    login_user(user)
    
    # Update user status to online
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET is_online = 1 WHERE id = :id', {'id': user.id})
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Login successful'})

@app.route('/api/users')
@login_required
def api_users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, name, email, profile_image, is_online, last_seen 
        FROM users WHERE id != :id
    ''', {'id': current_user.id})
    
    columns = [col[0].lower() for col in cursor.description]
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    
    users_list = []
    for row in rows:
        user_dict = dict(zip(columns, row))
        users_list.append({
            'id': user_dict['id'],
            'name': user_dict['name'],
            'email': user_dict['email'],
            'profile_image': user_dict['profile_image'],
            'is_online': bool(user_dict['is_online']),
            'last_seen': user_dict['last_seen'].strftime('%Y-%m-%d %H:%M:%S') if user_dict['last_seen'] else None
        })
    
    return jsonify({'success': True, 'users': users_list})

@app.route('/api/messages/<int:user_id>')
@login_required
def api_messages(user_id):
    conn = get_db()
    cursor = conn.cursor()
    
    # Get messages between current user and specified user
    cursor.execute('''
        SELECT m.*, 
               sender.name as sender_name,
               receiver.name as receiver_name
        FROM messages m
        JOIN users sender ON m.sender_id = sender.id
        JOIN users receiver ON m.receiver_id = receiver.id
        WHERE (m.sender_id = :current_user AND m.receiver_id = :other_user) 
           OR (m.sender_id = :other_user AND m.receiver_id = :current_user)
        ORDER BY m.timestamp ASC
    ''', {'current_user': current_user.id, 'other_user': user_id})
    
    columns = [col[0].lower() for col in cursor.description]
    rows = cursor.fetchall()
    
    # Mark messages as read
    cursor.execute('''
        UPDATE messages 
        SET is_read = 1 
        WHERE sender_id = :sender AND receiver_id = :receiver AND is_read = 0
    ''', {'sender': user_id, 'receiver': current_user.id})
    
    conn.commit()
    cursor.close()
    conn.close()
    
    messages_list = []
    for row in rows:
        msg = dict(zip(columns, row))
        messages_list.append({
            'id': msg['id'],
            'sender_id': msg['sender_id'],
            'receiver_id': msg['receiver_id'],
            'message_text': msg['message_text'],
            'file_url': msg['file_url'],
            'timestamp': msg['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
            'is_read': bool(msg['is_read'])
        })
    
    return jsonify({'success': True, 'messages': messages_list})

@app.route('/api/upload', methods=['POST'])
@login_required
def api_upload():
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No file selected'}), 400
    
    if file:
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        file_url = f"/static/uploads/{filename}"
        return jsonify({'success': True, 'file_url': file_url})
    
    return jsonify({'success': False, 'message': 'Upload failed'}), 500

# WebSocket Events
@socketio.on('connect')
def handle_connect():
    if current_user.is_authenticated:
        # Update user status to online
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET is_online = 1 WHERE id = :id', {'id': current_user.id})
        conn.commit()
        cursor.close()
        conn.close()
        
        # Notify all users that this user is online
        emit('user_online', {
            'user_id': current_user.id,
            'name': current_user.name
        }, broadcast=True)
        
        print(f'User {current_user.name} connected')

@socketio.on('disconnect')
def handle_disconnect():
    if current_user.is_authenticated:
        # Update user status to offline
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET is_online = 0, last_seen = :last_seen WHERE id = :id',
                       {'last_seen': datetime.now(), 'id': current_user.id})
        conn.commit()
        cursor.close()
        conn.close()
        
        # Notify all users that this user is offline
        emit('user_offline', {
            'user_id': current_user.id,
            'name': current_user.name,
            'last_seen': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }, broadcast=True)
        
        print(f'User {current_user.name} disconnected')

@socketio.on('send_message')
def handle_send_message(data):
    if not current_user.is_authenticated:
        return
    
    receiver_id = data.get('receiver_id')
    message_text = data.get('message_text')
    file_url = data.get('file_url')
    
    # Save message to database
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO messages (sender_id, receiver_id, message_text, file_url)
        VALUES (:sender, :receiver, :message, :file)
    ''', {'sender': current_user.id, 'receiver': receiver_id, 'message': message_text, 'file': file_url})
    
    # Get the last inserted ID
    cursor.execute('SELECT messages_seq.CURRVAL FROM DUAL')
    message_id = cursor.fetchone()[0]
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    conn.commit()
    cursor.close()
    conn.close()
    
    # Prepare message data
    message_data = {
        'id': message_id,
        'sender_id': current_user.id,
        'sender_name': current_user.name,
        'receiver_id': receiver_id,
        'message_text': message_text,
        'file_url': file_url,
        'timestamp': timestamp
    }
    
    # Emit to sender (confirmation)
    emit('receive_message', message_data)
    
    # Emit to receiver (broadcast to all, they'll filter by receiver_id)
    emit('receive_message', message_data, broadcast=True)

@socketio.on('typing')
def handle_typing(data):
    if not current_user.is_authenticated:
        return
    
    emit('user_typing', {
        'user_id': current_user.id,
        'name': current_user.name,
        'receiver_id': data.get('receiver_id'),
        'is_typing': data.get('is_typing')
    }, broadcast=True)

if __name__ == '__main__':
    print("🚀 Starting ChatPoint server with Oracle Database...")
    print("📡 Server running on http://localhost:5000")
    print("💬 Real-time chat enabled with WebSockets")
    print("🗄️  Using Oracle Database")
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
