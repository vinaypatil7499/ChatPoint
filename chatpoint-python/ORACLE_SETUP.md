# ChatPoint - Oracle Database Setup Guide

## 🗄️ Using Oracle Database with ChatPoint

This guide will help you set up ChatPoint with Oracle Database 10g/11g/19c/21c.

---

## Prerequisites

### 1. Install Oracle Database

**Oracle Database XE (Express Edition) - Free:**
- Download from: https://www.oracle.com/database/technologies/xe-downloads.html
- Recommended for learning and development
- Limited to 11GB of user data

**Oracle Database Standard/Enterprise:**
- Download from: https://www.oracle.com/database/technologies/oracle-database-software-downloads.html
- Full-featured version

**Installation:**
- Windows: Run installer, set SYSTEM password
- Linux: Follow Oracle installation guide
- Mac: Use Docker (Oracle doesn't support Mac natively)

### 2. Install Oracle Instant Client

Required for cx_Oracle Python library:

**Download:**
https://www.oracle.com/database/technologies/instant-client/downloads.html

**Windows:**
1. Download "Basic" package
2. Extract to `C:\oracle\instantclient_19_x`
3. Add to PATH environment variable

**Linux:**
```bash
# Ubuntu/Debian
sudo apt-get install libaio1
wget https://download.oracle.com/otn_software/linux/instantclient/...
sudo alien -i oracle-instantclient*.rpm

# Or use package manager
sudo apt-get install oracle-instantclient-basic
```

**Mac (via Docker):**
```bash
docker pull container-registry.oracle.com/database/express:latest
docker run -d -p 1521:1521 -e ORACLE_PWD=password oracle/database:19.3.0-ee
```

---

## Quick Setup (5 Steps)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements_oracle.txt
```

This installs Flask and `cx_Oracle`.

### Step 2: Start Oracle Database

**Windows:**
```bash
# Start Oracle service
net start OracleServiceXE
net start OracleXETNSListener
```

**Linux:**
```bash
sudo systemctl start oracle-xe
```

**Docker:**
```bash
docker start oracle-xe
```

### Step 3: Create Database User

Connect as SYSTEM user:

```bash
sqlplus system/password@XE
```

Run these commands:

```sql
-- Create user
CREATE USER chatpoint IDENTIFIED BY chatpoint123;

-- Grant privileges
GRANT CONNECT, RESOURCE TO chatpoint;
GRANT CREATE SESSION TO chatpoint;
GRANT CREATE TABLE TO chatpoint;
GRANT CREATE SEQUENCE TO chatpoint;
GRANT CREATE TRIGGER TO chatpoint;
GRANT UNLIMITED TABLESPACE TO chatpoint;

-- Exit
EXIT;
```

### Step 4: Configure Credentials

Edit `init_db_oracle.py` and `app_oracle.py`:

```python
ORACLE_CONFIG = {
    'user': 'chatpoint',
    'password': 'chatpoint123',
    'dsn': 'localhost:1521/XE',  # host:port/service_name
    'encoding': 'UTF-8'
}
```

**DSN Format:**
- XE: `localhost:1521/XE`
- Standard: `localhost:1521/ORCL`
- Custom: `hostname:port/service_name`

### Step 5: Initialize Database

```bash
python init_db_oracle.py
```

You should see:
```
✅ Connected to Oracle Database
✅ Created users_seq sequence
✅ Created messages_seq sequence
✅ Created users table
✅ Created messages table
```

### Step 6: Run Application

```bash
python app_oracle.py
```

### Step 7: Access Application

Open: **http://localhost:5000**

---

## Using SQL Developer / SQL*Plus

### SQL Developer (GUI Tool)

**Download:**
https://www.oracle.com/tools/downloads/sqldev-downloads.html

**Connect:**
1. Open SQL Developer
2. Click "+" to create connection
3. Enter details:
   ```
   Connection Name: ChatPoint
   Username: chatpoint
   Password: chatpoint123
   Hostname: localhost
   Port: 1521
   Service name: XE
   ```
4. Click "Test" then "Connect"

### SQL*Plus (Command Line)

**Connect:**
```bash
sqlplus chatpoint/chatpoint123@XE
```

**View Tables:**
```sql
SELECT table_name FROM user_tables;
```

**View Users:**
```sql
SELECT * FROM users;
```

**View Messages:**
```sql
SELECT * FROM messages;
```

---

## Database Schema

### Users Table

```sql
CREATE TABLE users (
    id NUMBER PRIMARY KEY,
    name VARCHAR2(100) NOT NULL,
    email VARCHAR2(100) UNIQUE NOT NULL,
    password VARCHAR2(255) NOT NULL,
    profile_image VARCHAR2(255) DEFAULT 'default.png',
    last_seen TIMESTAMP,
    is_online NUMBER(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Messages Table

```sql
CREATE TABLE messages (
    id NUMBER PRIMARY KEY,
    sender_id NUMBER NOT NULL,
    receiver_id NUMBER NOT NULL,
    message_text CLOB,
    file_url VARCHAR2(500),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read NUMBER(1) DEFAULT 0,
    FOREIGN KEY (sender_id) REFERENCES users(id),
    FOREIGN KEY (receiver_id) REFERENCES users(id)
);
```

### Sequences (Auto-increment)

```sql
CREATE SEQUENCE users_seq START WITH 1 INCREMENT BY 1;
CREATE SEQUENCE messages_seq START WITH 1 INCREMENT BY 1;
```

---

## Useful SQL Queries

### View All Users

```sql
SELECT * FROM users;
```

### View All Messages

```sql
SELECT * FROM messages;
```

### View Online Users

```sql
SELECT name, email, last_seen 
FROM users 
WHERE is_online = 1;
```

### View Messages with Names

```sql
SELECT 
    m.id,
    sender.name AS sender_name,
    receiver.name AS receiver_name,
    m.message_text,
    m.timestamp
FROM messages m
JOIN users sender ON m.sender_id = sender.id
JOIN users receiver ON m.receiver_id = receiver.id
ORDER BY m.timestamp DESC;
```

### Count Statistics

```sql
-- Total users
SELECT COUNT(*) as total_users FROM users;

-- Total messages
SELECT COUNT(*) as total_messages FROM messages;

-- Messages per user
SELECT 
    u.name,
    COUNT(m.id) as message_count
FROM users u
LEFT JOIN messages m ON u.id = m.sender_id
GROUP BY u.name
ORDER BY message_count DESC;
```

### Recent Activity

```sql
SELECT 
    name,
    email,
    last_seen,
    CASE WHEN is_online = 1 THEN 'Online' ELSE 'Offline' END as status
FROM users
ORDER BY last_seen DESC NULLS LAST;
```

---

## Troubleshooting

### Error: ORA-12154: TNS:could not resolve the connect identifier

**Solution:** Check DSN format
```python
'dsn': 'localhost:1521/XE'  # Correct
'dsn': 'XE'                  # Wrong
```

### Error: ORA-01017: invalid username/password

**Solution:** Verify credentials
```bash
sqlplus chatpoint/chatpoint123@XE
```

### Error: ORA-12541: TNS:no listener

**Solution:** Start Oracle listener
```bash
# Windows
lsnrctl start

# Linux
sudo systemctl start oracle-xe
```

### Error: DPI-1047: Cannot locate a 64-bit Oracle Client library

**Solution:** Install Oracle Instant Client and add to PATH

**Windows:**
```bash
set PATH=C:\oracle\instantclient_19_x;%PATH%
```

**Linux:**
```bash
export LD_LIBRARY_PATH=/usr/lib/oracle/19.x/client64/lib:$LD_LIBRARY_PATH
```

### Error: cx_Oracle module not found

**Solution:** Install cx_Oracle
```bash
pip install cx_Oracle
```

### Error: ORA-01950: no privileges on tablespace

**Solution:** Grant unlimited tablespace
```sql
GRANT UNLIMITED TABLESPACE TO chatpoint;
```

---

## Oracle vs MySQL vs SQLite

| Feature | SQLite | MySQL | Oracle |
|---------|--------|-------|--------|
| **Setup** | ✅ Zero config | ⚠️ Moderate | ⚠️ Complex |
| **Performance** | ⚡⚡⚡ | ⚡⚡⚡⚡ | ⚡⚡⚡⚡⚡ |
| **Scalability** | ⚠️ Limited | ✅ Good | ✅ Excellent |
| **Enterprise** | ❌ No | ✅ Yes | ✅ Yes |
| **Cost** | ✅ Free | ✅ Free | ⚠️ Paid (XE free) |
| **Learning** | ✅ Easy | ⚠️ Moderate | ⚠️ Advanced |
| **Resume Value** | ⚠️ Low | ✅ Good | ✅ Excellent |

---

## Oracle-Specific Features

### 1. Sequences (Auto-increment)

Oracle uses sequences instead of AUTO_INCREMENT:

```sql
CREATE SEQUENCE users_seq START WITH 1;

-- Use in trigger
CREATE OR REPLACE TRIGGER users_bir
BEFORE INSERT ON users
FOR EACH ROW
BEGIN
    SELECT users_seq.NEXTVAL INTO :NEW.id FROM DUAL;
END;
```

### 2. CLOB for Large Text

Oracle uses CLOB for large text fields:

```sql
message_text CLOB  -- Instead of TEXT
```

### 3. NUMBER(1) for Boolean

Oracle doesn't have BOOLEAN type:

```sql
is_online NUMBER(1) DEFAULT 0  -- 0=false, 1=true
```

### 4. VARCHAR2 Instead of VARCHAR

Oracle uses VARCHAR2:

```sql
name VARCHAR2(100)  -- Instead of VARCHAR(100)
```

---

## Backup & Restore

### Export Database

**Using Data Pump:**
```bash
expdp chatpoint/chatpoint123@XE \
  schemas=chatpoint \
  directory=DATA_PUMP_DIR \
  dumpfile=chatpoint_backup.dmp \
  logfile=chatpoint_backup.log
```

**Using SQL Developer:**
1. Right-click schema
2. Export → Data Pump Export
3. Select location and options
4. Click "Finish"

### Import Database

```bash
impdp chatpoint/chatpoint123@XE \
  schemas=chatpoint \
  directory=DATA_PUMP_DIR \
  dumpfile=chatpoint_backup.dmp \
  logfile=chatpoint_restore.log
```

### Simple Backup (SQL Script)

```bash
# Export schema
sqlplus chatpoint/chatpoint123@XE @export_schema.sql > backup.sql

# Import schema
sqlplus chatpoint/chatpoint123@XE @backup.sql
```

---

## Performance Optimization

### 1. Analyze Tables

```sql
ANALYZE TABLE users COMPUTE STATISTICS;
ANALYZE TABLE messages COMPUTE STATISTICS;
```

### 2. Check Indexes

```sql
SELECT index_name, table_name, column_name
FROM user_ind_columns
WHERE table_name IN ('USERS', 'MESSAGES');
```

### 3. View Execution Plan

```sql
EXPLAIN PLAN FOR
SELECT * FROM messages WHERE sender_id = 1;

SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
```

### 4. Monitor Performance

```sql
-- View active sessions
SELECT username, status, machine 
FROM v$session 
WHERE username = 'CHATPOINT';

-- View SQL execution
SELECT sql_text, executions, elapsed_time
FROM v$sql
WHERE parsing_schema_name = 'CHATPOINT';
```

---

## Production Deployment

### 1. Create Dedicated User

```sql
CREATE USER chatpoint_prod IDENTIFIED BY "StrongP@ssw0rd!";
GRANT CONNECT, RESOURCE TO chatpoint_prod;
```

### 2. Use Connection Pooling

Already implemented in `app_oracle.py` using cx_Oracle connection pooling.

### 3. Enable Auditing

```sql
AUDIT SELECT, INSERT, UPDATE, DELETE ON users;
AUDIT SELECT, INSERT, UPDATE, DELETE ON messages;
```

### 4. Regular Backups

```bash
# Daily backup cron job
0 2 * * * expdp chatpoint/password@XE schemas=chatpoint dumpfile=backup_$(date +\%Y\%m\%d).dmp
```

### 5. Monitor Tablespace

```sql
SELECT 
    tablespace_name,
    ROUND(SUM(bytes)/1024/1024, 2) AS size_mb
FROM dba_data_files
GROUP BY tablespace_name;
```

---

## Oracle XE Limitations

Oracle XE (Express Edition) has these limits:
- **Database Size**: 11GB of user data
- **RAM**: 1GB
- **CPU**: 1 processor
- **Pluggable Databases**: 1

For production with more users, consider Standard or Enterprise Edition.

---

## Additional Resources

- **Oracle Documentation**: https://docs.oracle.com/en/database/
- **cx_Oracle Documentation**: https://cx-oracle.readthedocs.io/
- **SQL Developer**: https://www.oracle.com/tools/downloads/sqldev-downloads.html
- **Oracle Learning**: https://learn.oracle.com/

---

## File Structure

```
chatpoint-python/
├── app_oracle.py              # Flask app with Oracle
├── init_db_oracle.py          # Oracle database setup
├── requirements_oracle.txt    # Dependencies with cx_Oracle
├── chatpoint_oracle_schema.sql # SQL schema
└── ORACLE_SETUP.md           # This file
```

---

## Next Steps

1. ✅ Install Oracle Database XE
2. ✅ Install Oracle Instant Client
3. ✅ Install Python dependencies
4. ✅ Create database user
5. ✅ Configure credentials
6. ✅ Run initialization script
7. ✅ Start application
8. ✅ Use SQL Developer to view data

---

**Enjoy using ChatPoint with Oracle Database!** 🗄️💬
