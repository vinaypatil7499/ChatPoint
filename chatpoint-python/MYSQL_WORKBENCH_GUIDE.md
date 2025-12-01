# MySQL Workbench - Visual Guide for ChatPoint

## 📊 Complete Guide to Using MySQL Workbench with ChatPoint

---

## Part 1: Installation

### Download MySQL Workbench
1. Go to: https://dev.mysql.com/downloads/workbench/
2. Select your operating system
3. Download and install

**Or install with MySQL Server:**
- Windows: Use MySQL Installer (includes Workbench)
- Mac: `brew install --cask mysqlworkbench`
- Linux: `sudo apt install mysql-workbench`

---

## Part 2: First Time Setup

### Step 1: Open MySQL Workbench
Launch the application

### Step 2: Create Connection
1. Click the **"+"** icon next to "MySQL Connections"
2. Fill in connection details:
   ```
   Connection Name: ChatPoint
   Hostname: localhost
   Port: 3306
   Username: root
   Password: (click "Store in Vault" and enter your password)
   ```
3. Click **"Test Connection"**
4. If successful, click **"OK"**

### Step 3: Connect to Database
1. Double-click the "ChatPoint" connection
2. Enter password if prompted
3. You're connected! 🎉

---

## Part 3: Creating the Database

### Method 1: Using the Script (Recommended)

1. Click **"File"** → **"Open SQL Script"**
2. Navigate to `chatpoint_schema.sql`
3. Click **"Open"**
4. Click the **lightning bolt** icon (⚡) to execute
5. Check output panel for success messages

### Method 2: Using init_db_mysql.py

1. Open terminal
2. Run: `python init_db_mysql.py`
3. Refresh MySQL Workbench (right-click "Schemas" → "Refresh All")

### Method 3: Manual Creation

1. Click **"Create a new schema"** icon (database with +)
2. Name: `chatpoint`
3. Click **"Apply"**
4. Copy SQL from `chatpoint_schema.sql`
5. Paste in query window
6. Execute

---

## Part 4: Viewing the Database

### Navigate to Your Database

1. In left panel, expand **"Schemas"**
2. Find **"chatpoint"**
3. Expand to see:
   - Tables
     - users
     - messages
   - Views
   - Stored Procedures
   - Functions

### View Table Structure

**Right-click on "users" table:**
- **"Select Rows - Limit 1000"** → View data
- **"Table Inspector"** → See details
- **"Alter Table"** → Modify structure

---

## Part 5: Running Queries

### Open Query Tab

1. Click **"File"** → **"New Query Tab"**
   Or press: `Ctrl+T` (Windows/Linux) or `Cmd+T` (Mac)

### View All Users

```sql
SELECT * FROM chatpoint.users;
```

Click ⚡ (Execute) or press `Ctrl+Enter`

### View All Messages

```sql
SELECT * FROM chatpoint.messages;
```

### View Messages with Names

```sql
SELECT 
    m.id,
    sender.name AS sender,
    receiver.name AS receiver,
    m.message_text,
    m.timestamp
FROM chatpoint.messages m
JOIN chatpoint.users sender ON m.sender_id = sender.id
JOIN chatpoint.users receiver ON m.receiver_id = receiver.id
ORDER BY m.timestamp DESC;
```

---

## Part 6: Common Tasks

### 1. View Online Users

```sql
SELECT 
    name,
    email,
    last_seen,
    is_online
FROM chatpoint.users
WHERE is_online = 1;
```

### 2. Count Total Messages

```sql
SELECT COUNT(*) as total_messages 
FROM chatpoint.messages;
```

### 3. Messages Between Two Users

```sql
SELECT 
    sender.name AS from_user,
    message_text,
    timestamp
FROM chatpoint.messages m
JOIN chatpoint.users sender ON m.sender_id = sender.id
WHERE (sender_id = 1 AND receiver_id = 2)
   OR (sender_id = 2 AND receiver_id = 1)
ORDER BY timestamp ASC;
```

### 4. Recent Activity

```sql
SELECT 
    name,
    email,
    last_seen,
    CASE 
        WHEN is_online = 1 THEN 'Online'
        ELSE 'Offline'
    END as status
FROM chatpoint.users
ORDER BY last_seen DESC;
```

### 5. Message Statistics

```sql
SELECT 
    u.name,
    COUNT(m.id) as messages_sent
FROM chatpoint.users u
LEFT JOIN chatpoint.messages m ON u.id = m.sender_id
GROUP BY u.id, u.name
ORDER BY messages_sent DESC;
```

---

## Part 7: Data Management

### Insert Test User (Manual)

```sql
INSERT INTO chatpoint.users (name, email, password, is_online)
VALUES ('Test User', 'test@example.com', 'hashed_password_here', 0);
```

**Note:** Don't insert passwords manually! Use the registration form.

### Update User Status

```sql
UPDATE chatpoint.users
SET is_online = 1
WHERE email = 'alice@test.com';
```

### Delete Old Messages

```sql
DELETE FROM chatpoint.messages
WHERE timestamp < DATE_SUB(NOW(), INTERVAL 30 DAY);
```

### Clear All Messages (Careful!)

```sql
DELETE FROM chatpoint.messages;
```

### Reset Database

```sql
DROP DATABASE chatpoint;
```

Then run `python init_db_mysql.py` again.

---

## Part 8: Export & Backup

### Export Database

1. Click **"Server"** → **"Data Export"**
2. Select **"chatpoint"** schema
3. Choose export options:
   - **"Export to Self-Contained File"**
   - Select location (e.g., `chatpoint_backup.sql`)
4. Click **"Start Export"**

### Import Database

1. Click **"Server"** → **"Data Import"**
2. Select **"Import from Self-Contained File"**
3. Browse to your backup file
4. Select **"chatpoint"** as target schema
5. Click **"Start Import"**

### Quick Backup (Command Line)

```bash
mysqldump -u root -p chatpoint > chatpoint_backup.sql
```

### Quick Restore (Command Line)

```bash
mysql -u root -p chatpoint < chatpoint_backup.sql
```

---

## Part 9: Visual Query Builder

### Use Visual Query Builder

1. Click **"Database"** → **"Query Database"**
2. Drag tables from left panel
3. Select columns
4. Add conditions
5. Click **"Execute"**

**Example:**
- Drag "users" table
- Select: name, email, is_online
- Add condition: is_online = 1
- Execute to see online users

---

## Part 10: Performance Monitoring

### View Query Performance

1. Run a query
2. Check **"Execution Time"** in output panel
3. Click **"Explain"** button to see query plan

### Slow Query Log

```sql
-- Enable slow query log
SET GLOBAL slow_query_log = 'ON';
SET GLOBAL long_query_time = 2;

-- View slow queries
SELECT * FROM mysql.slow_log;
```

### Index Usage

```sql
-- Show indexes on users table
SHOW INDEX FROM chatpoint.users;

-- Show indexes on messages table
SHOW INDEX FROM chatpoint.messages;
```

---

## Part 11: User Management

### Create New Database User

```sql
CREATE USER 'chatpoint_user'@'localhost' 
IDENTIFIED BY 'strong_password';
```

### Grant Permissions

```sql
GRANT ALL PRIVILEGES ON chatpoint.* 
TO 'chatpoint_user'@'localhost';

FLUSH PRIVILEGES;
```

### View Users

```sql
SELECT User, Host FROM mysql.user;
```

### Change Password

```sql
ALTER USER 'root'@'localhost' 
IDENTIFIED BY 'new_password';
```

---

## Part 12: Useful Shortcuts

### Keyboard Shortcuts

| Action | Windows/Linux | Mac |
|--------|---------------|-----|
| New Query Tab | `Ctrl+T` | `Cmd+T` |
| Execute Query | `Ctrl+Enter` | `Cmd+Enter` |
| Execute All | `Ctrl+Shift+Enter` | `Cmd+Shift+Enter` |
| Format Query | `Ctrl+B` | `Cmd+B` |
| Comment Line | `Ctrl+/` | `Cmd+/` |
| Save Script | `Ctrl+S` | `Cmd+S` |
| Find | `Ctrl+F` | `Cmd+F` |
| Replace | `Ctrl+H` | `Cmd+H` |

---

## Part 13: Troubleshooting

### Can't Connect to MySQL

**Solution 1:** Check if MySQL is running
```bash
# Windows
net start MySQL80

# Mac
brew services start mysql

# Linux
sudo systemctl start mysql
```

**Solution 2:** Check port 3306
```bash
netstat -an | grep 3306
```

**Solution 3:** Reset password
```bash
mysql -u root -p
ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
```

### Database Not Showing

**Solution:** Refresh schemas
- Right-click "Schemas" → "Refresh All"

### Query Error

**Solution:** Check syntax
- Look at error message in output panel
- Verify table and column names
- Check for typos

### Slow Queries

**Solution:** Add indexes
```sql
CREATE INDEX idx_custom ON chatpoint.messages(sender_id, receiver_id);
```

---

## Part 14: Best Practices

### 1. Always Backup Before Changes
```sql
-- Before major changes
mysqldump -u root -p chatpoint > backup_before_change.sql
```

### 2. Use Transactions for Multiple Changes
```sql
START TRANSACTION;

UPDATE chatpoint.users SET is_online = 0;
DELETE FROM chatpoint.messages WHERE timestamp < '2024-01-01';

COMMIT;  -- or ROLLBACK if something went wrong
```

### 3. Test Queries on Small Data First
```sql
-- Test with LIMIT first
SELECT * FROM chatpoint.messages LIMIT 10;

-- Then run full query
SELECT * FROM chatpoint.messages;
```

### 4. Comment Your Queries
```sql
-- Get all messages from last 7 days
SELECT * FROM chatpoint.messages
WHERE timestamp > DATE_SUB(NOW(), INTERVAL 7 DAY);
```

### 5. Use Proper Naming
```sql
-- Good
SELECT u.name, m.message_text
FROM users u
JOIN messages m ON u.id = m.sender_id;

-- Bad
SELECT t1.c1, t2.c2
FROM table1 t1
JOIN table2 t2 ON t1.id = t2.fk;
```

---

## Part 15: Advanced Features

### Create View for Easy Queries

```sql
CREATE VIEW message_details AS
SELECT 
    m.id,
    sender.name AS sender_name,
    receiver.name AS receiver_name,
    m.message_text,
    m.timestamp
FROM chatpoint.messages m
JOIN chatpoint.users sender ON m.sender_id = sender.id
JOIN chatpoint.users receiver ON m.receiver_id = receiver.id;

-- Now use it easily
SELECT * FROM message_details;
```

### Create Stored Procedure

```sql
DELIMITER //

CREATE PROCEDURE GetUserMessages(IN userId INT)
BEGIN
    SELECT * FROM chatpoint.messages
    WHERE sender_id = userId OR receiver_id = userId
    ORDER BY timestamp DESC;
END //

DELIMITER ;

-- Call it
CALL GetUserMessages(1);
```

### Create Trigger

```sql
DELIMITER //

CREATE TRIGGER update_last_seen
AFTER INSERT ON chatpoint.messages
FOR EACH ROW
BEGIN
    UPDATE chatpoint.users
    SET last_seen = NOW()
    WHERE id = NEW.sender_id;
END //

DELIMITER ;
```

---

## Part 16: ER Diagram

### Create Visual Database Diagram

1. Click **"Database"** → **"Reverse Engineer"**
2. Select connection
3. Select **"chatpoint"** schema
4. Click **"Execute"**
5. View ER diagram showing:
   - Tables
   - Relationships
   - Foreign keys

### Export Diagram

1. Click **"File"** → **"Export"**
2. Choose format (PNG, PDF, SVG)
3. Save

---

## Quick Reference Card

### Essential Queries for ChatPoint

```sql
-- View all users
SELECT * FROM chatpoint.users;

-- View all messages
SELECT * FROM chatpoint.messages;

-- Online users
SELECT name FROM chatpoint.users WHERE is_online = 1;

-- Message count
SELECT COUNT(*) FROM chatpoint.messages;

-- Recent messages
SELECT * FROM chatpoint.messages ORDER BY timestamp DESC LIMIT 10;

-- User's messages
SELECT * FROM chatpoint.messages WHERE sender_id = 1;

-- Conversation between users
SELECT * FROM chatpoint.messages 
WHERE (sender_id = 1 AND receiver_id = 2) 
   OR (sender_id = 2 AND receiver_id = 1)
ORDER BY timestamp;
```

---

## Resources

- **MySQL Workbench Manual**: https://dev.mysql.com/doc/workbench/en/
- **MySQL Documentation**: https://dev.mysql.com/doc/
- **SQL Tutorial**: https://www.w3schools.com/sql/
- **Video Tutorials**: Search "MySQL Workbench tutorial" on YouTube

---

**Happy querying with MySQL Workbench!** 🗄️✨
