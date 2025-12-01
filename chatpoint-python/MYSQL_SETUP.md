# ChatPoint - MySQL Setup Guide

## 🗄️ Using MySQL Instead of SQLite

This guide will help you set up ChatPoint with MySQL database and MySQL Workbench.

---

## Prerequisites

### 1. Install MySQL Server

**Windows:**
- Download MySQL Installer from: https://dev.mysql.com/downloads/installer/
- Run installer and select "MySQL Server"
- Set root password during installation
- Remember your password!

**Mac:**
```bash
brew install mysql
brew services start mysql
mysql_secure_installation
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install mysql-server
sudo systemctl start mysql
sudo mysql_secure_installation
```

### 2. Install MySQL Workbench

Download from: https://dev.mysql.com/downloads/workbench/

Or:
- **Windows**: Use MySQL Installer
- **Mac**: `brew install --cask mysqlworkbench`
- **Linux**: `sudo apt install mysql-workbench`

---

## Quick Setup (5 Steps)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements_mysql.txt
```

This installs Flask and `mysql-connector-python`.

### Step 2: Configure MySQL Credentials

Open `init_db_mysql.py` and update:

```python
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',              # Your MySQL username
    'password': 'your_password',  # Your MySQL password
    'port': 3306
}
```

Also update the same in `app_mysql.py`:

```python
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',              # Your MySQL username
    'password': 'your_password',  # Your MySQL password
    'database': 'chatpoint',
    'port': 3306
}
```

### Step 3: Initialize Database

```bash
python init_db_mysql.py
```

You should see:
```
✅ MySQL connection successful!
✅ Database 'chatpoint' created successfully!
✅ Table 'users' created successfully!
✅ Table 'messages' created successfully!
```

### Step 4: Run the Application

```bash
python app_mysql.py
```

### Step 5: Open Browser

Go to: **http://localhost:5000**

---

## Using MySQL Workbench

### Connect to Database

1. Open MySQL Workbench
2. Click "+" to create new connection
3. Enter details:
   - Connection Name: ChatPoint
   - Hostname: localhost
   - Port: 3306
   - Username: root
   - Password: (your password)
4. Click "Test Connection"
5. Click "OK"

### View Database

1. Double-click "ChatPoint" connection
2. In left panel, expand "Schemas"
3. Find "chatpoint" database
4. Expand to see tables:
   - users
   - messages

### View Tables

**View Users:**
```sql
SELECT * FROM chatpoint.users;
```

**View Messages:**
```sql
SELECT * FROM chatpoint.messages;
```

**View Messages with User Names:**
```sql
SELECT 
    m.id,
    sender.name AS sender_name,
    receiver.name AS receiver_name,
    m.message_text,
    m.timestamp
FROM chatpoint.messages m
JOIN chatpoint.users sender ON m.sender_id = sender.id
JOIN chatpoint.users receiver ON m.receiver_id = receiver.id
ORDER BY m.timestamp DESC;
```

### Useful Queries

**Count Users:**
```sql
SELECT COUNT(*) as total_users FROM chatpoint.users;
```

**Count Messages:**
```sql
SELECT COUNT(*) as total_messages FROM chatpoint.messages;
```

**Online Users:**
```sql
SELECT name, email, last_seen 
FROM chatpoint.users 
WHERE is_online = 1;
```

**Recent Messages:**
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
LIMIT 10;
```

**Messages Between Two Users:**
```sql
SELECT 
    sender.name AS sender,
    message_text,
    timestamp
FROM chatpoint.messages m
JOIN chatpoint.users sender ON m.sender_id = sender.id
WHERE (sender_id = 1 AND receiver_id = 2)
   OR (sender_id = 2 AND receiver_id = 1)
ORDER BY timestamp ASC;
```

---

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    profile_image VARCHAR(255) DEFAULT 'default.png',
    last_seen TIMESTAMP NULL,
    is_online BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Messages Table

```sql
CREATE TABLE messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    message_text TEXT,
    file_url VARCHAR(500),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (sender_id) REFERENCES users(id),
    FOREIGN KEY (receiver_id) REFERENCES users(id)
);
```

---

## Troubleshooting

### Error: Access denied for user 'root'@'localhost'

**Solution:** Wrong password. Update password in config files.

### Error: Can't connect to MySQL server

**Solution:** MySQL is not running.

**Windows:**
```bash
# Start MySQL service
net start MySQL80
```

**Mac:**
```bash
brew services start mysql
```

**Linux:**
```bash
sudo systemctl start mysql
```

### Error: Unknown database 'chatpoint'

**Solution:** Run `python init_db_mysql.py` first.

### Error: Module 'mysql.connector' not found

**Solution:** Install MySQL connector:
```bash
pip install mysql-connector-python
```

### Port 3306 already in use

**Solution:** Another MySQL instance is running. Stop it or change port.

---

## MySQL Workbench Tips

### 1. Export Database

1. Server → Data Export
2. Select "chatpoint" schema
3. Choose export location
4. Click "Start Export"

### 2. Import Database

1. Server → Data Import
2. Select import file
3. Click "Start Import"

### 3. Create Backup

```sql
-- In MySQL Workbench, run:
mysqldump -u root -p chatpoint > chatpoint_backup.sql
```

### 4. Restore Backup

```sql
mysql -u root -p chatpoint < chatpoint_backup.sql
```

### 5. View Table Structure

```sql
DESCRIBE chatpoint.users;
DESCRIBE chatpoint.messages;
```

### 6. Reset Database

```sql
DROP DATABASE chatpoint;
```

Then run `python init_db_mysql.py` again.

---

## Advantages of MySQL over SQLite

✅ **Better Performance**: Handles concurrent users better
✅ **Scalability**: Can handle millions of records
✅ **Remote Access**: Can connect from other machines
✅ **User Management**: Multiple users with different permissions
✅ **Backup Tools**: Better backup and recovery options
✅ **MySQL Workbench**: Visual database management
✅ **Production Ready**: Used by major companies

---

## File Structure

```
chatpoint-python/
├── app_mysql.py              # Flask app with MySQL
├── init_db_mysql.py          # MySQL database setup
├── requirements_mysql.txt    # Dependencies with MySQL
├── MYSQL_SETUP.md           # This file
│
├── app.py                    # Original SQLite version
├── init_db.py               # SQLite setup
└── requirements.txt         # SQLite dependencies
```

---

## Switching Between SQLite and MySQL

**Use SQLite (Simple, for learning):**
```bash
python app.py
```

**Use MySQL (Production-ready):**
```bash
python app_mysql.py
```

Both versions use the same frontend files (HTML/CSS/JS).

---

## Production Deployment with MySQL

For production:

1. **Use Strong Password**
   ```python
   'password': 'VeryStr0ng!P@ssw0rd'
   ```

2. **Create Dedicated User**
   ```sql
   CREATE USER 'chatpoint_user'@'localhost' 
   IDENTIFIED BY 'strong_password';
   
   GRANT ALL PRIVILEGES ON chatpoint.* 
   TO 'chatpoint_user'@'localhost';
   
   FLUSH PRIVILEGES;
   ```

3. **Enable SSL**
   ```python
   MYSQL_CONFIG = {
       'host': 'localhost',
       'user': 'chatpoint_user',
       'password': 'strong_password',
       'database': 'chatpoint',
       'ssl_ca': '/path/to/ca.pem',
       'ssl_disabled': False
   }
   ```

4. **Use Connection Pooling** (already implemented)

5. **Regular Backups**
   ```bash
   # Daily backup cron job
   0 2 * * * mysqldump -u root -p chatpoint > /backups/chatpoint_$(date +\%Y\%m\%d).sql
   ```

---

## MySQL Workbench Features

### 1. Visual Query Builder
- Drag and drop tables
- Build queries visually
- No SQL knowledge needed

### 2. Database Design
- Create ER diagrams
- Design tables visually
- Forward engineer to database

### 3. Performance Dashboard
- Monitor queries
- View slow queries
- Optimize performance

### 4. User Management
- Create users
- Set permissions
- Manage access

### 5. Import/Export Wizard
- Import CSV files
- Export to various formats
- Batch operations

---

## Next Steps

1. ✅ Install MySQL and MySQL Workbench
2. ✅ Configure credentials
3. ✅ Run `init_db_mysql.py`
4. ✅ Run `app_mysql.py`
5. ✅ Open MySQL Workbench
6. ✅ Connect to database
7. ✅ Start chatting!

---

## Support

**MySQL Documentation:** https://dev.mysql.com/doc/
**MySQL Workbench Manual:** https://dev.mysql.com/doc/workbench/en/

---

**Enjoy using ChatPoint with MySQL!** 🗄️💬
