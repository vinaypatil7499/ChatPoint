# ChatPoint - Quick Reference Card

## 🚀 Quick Commands

### SQLite Version (Simple)
```bash
pip install -r requirements.txt
python init_db.py
python app.py
```
Open: http://localhost:5000

### MySQL Version (Production)
```bash
pip install -r requirements_mysql.txt
# Edit credentials in init_db_mysql.py and app_mysql.py
python init_db_mysql.py
python app_mysql.py
```
Open: http://localhost:5000

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `app.py` | SQLite version |
| `app_mysql.py` | MySQL version |
| `init_db.py` | Setup SQLite |
| `init_db_mysql.py` | Setup MySQL |
| `chatpoint_schema.sql` | Import in MySQL Workbench |

---

## 🗄️ MySQL Workbench Quick Guide

### Connect to Database
1. Open MySQL Workbench
2. Click "+" to add connection
3. Name: ChatPoint, Host: localhost, User: root
4. Test connection → OK

### View Data
```sql
-- All users
SELECT * FROM chatpoint.users;

-- All messages
SELECT * FROM chatpoint.messages;

-- Online users
SELECT name FROM chatpoint.users WHERE is_online = 1;
```

### Import Schema
1. File → Open SQL Script
2. Select `chatpoint_schema.sql`
3. Click ⚡ Execute

---

## 🔧 Configuration

### MySQL Credentials
Edit in `init_db_mysql.py` and `app_mysql.py`:
```python
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',           # Your username
    'password': 'your_pass',  # Your password
    'port': 3306
}
```

---

## 🐛 Troubleshooting

### Port 5000 in use
```bash
# Change port in app.py or app_mysql.py
socketio.run(app, port=8000)
```

### MySQL won't connect
```bash
# Windows
net start MySQL80

# Mac
brew services start mysql

# Linux
sudo systemctl start mysql
```

### Module not found
```bash
pip install -r requirements.txt
# or
pip install -r requirements_mysql.txt
```

### Reset database
```bash
# SQLite
rm database.db
python init_db.py

# MySQL
DROP DATABASE chatpoint;
python init_db_mysql.py
```

---

## 📊 Useful SQL Queries

### User Statistics
```sql
SELECT 
    COUNT(*) as total_users,
    SUM(is_online) as online_users
FROM chatpoint.users;
```

### Message Count
```sql
SELECT COUNT(*) as total_messages 
FROM chatpoint.messages;
```

### Recent Activity
```sql
SELECT name, last_seen 
FROM chatpoint.users 
ORDER BY last_seen DESC 
LIMIT 5;
```

### Conversation History
```sql
SELECT 
    sender.name AS from_user,
    receiver.name AS to_user,
    message_text,
    timestamp
FROM chatpoint.messages m
JOIN chatpoint.users sender ON m.sender_id = sender.id
JOIN chatpoint.users receiver ON m.receiver_id = receiver.id
ORDER BY timestamp DESC
LIMIT 20;
```

---

## 📚 Documentation Files

| File | Description |
|------|-------------|
| `README.md` | Main overview |
| `INSTALL.md` | Installation guide |
| `QUICKSTART.md` | 3-minute start |
| `MYSQL_SETUP.md` | MySQL setup |
| `MYSQL_WORKBENCH_GUIDE.md` | Workbench tutorial |
| `SQLITE_VS_MYSQL.md` | Comparison |
| `PROJECT_DOCUMENTATION.md` | Technical docs |

---

## 🎯 Testing Checklist

- [ ] Register new user
- [ ] Login with credentials
- [ ] See contacts list
- [ ] Send text message
- [ ] Upload image
- [ ] See online status
- [ ] Test typing indicator
- [ ] Search users
- [ ] Test with 2 browsers

---

## 🔑 Default Test Accounts

Create these for testing:

**User 1:**
- Name: Alice
- Email: alice@test.com
- Password: password123

**User 2:**
- Name: Bob
- Email: bob@test.com
- Password: password123

---

## 💡 Pro Tips

1. **Use 2 browsers** to test real-time chat
2. **Check browser console** (F12) for errors
3. **Check terminal** for server logs
4. **Use MySQL Workbench** to view database
5. **Backup database** before major changes

---

## 🆘 Getting Help

1. Check documentation files
2. Read error messages carefully
3. Google the error
4. Check MySQL/Flask documentation
5. Ask your instructor/peers

---

## 🎓 Learning Resources

- **Flask**: https://flask.palletsprojects.com/
- **Socket.IO**: https://socket.io/docs/
- **MySQL**: https://dev.mysql.com/doc/
- **SQL Tutorial**: https://www.w3schools.com/sql/

---

**Keep this card handy while developing!** 📌
