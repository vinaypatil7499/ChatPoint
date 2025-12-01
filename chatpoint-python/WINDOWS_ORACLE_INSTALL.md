# Windows Oracle Installation - Step by Step

## 📋 Complete Guide to Install Oracle on Windows

---

## Part 1: Download Oracle Database XE

### Step 1: Create Oracle Account (Free)

1. Go to: https://profile.oracle.com/myprofile/account/create-account.jspx
2. Fill in your details
3. Verify your email
4. Login to your Oracle account

### Step 2: Download Oracle Database XE

1. Go to: https://www.oracle.com/database/technologies/xe-downloads.html
2. Click on **"Oracle Database 21c Express Edition for Windows x64"**
3. Accept the license agreement
4. Download: `OracleXE213_Win64.zip` (about 2.7 GB)
5. Save to your Downloads folder

---

## Part 2: Install Oracle Database XE

### Step 1: Extract the ZIP file

1. Right-click `OracleXE213_Win64.zip`
2. Select "Extract All..."
3. Extract to: `C:\Oracle\`
4. You should have: `C:\Oracle\OracleXE213_Win64\`

### Step 2: Run the Installer

1. Open the extracted folder: `C:\Oracle\OracleXE213_Win64\`
2. Right-click `setup.exe`
3. Select **"Run as administrator"**
4. Click "Yes" on UAC prompt

### Step 3: Installation Wizard

1. **Welcome Screen**: Click "Next"
2. **License Agreement**: Accept and click "Next"
3. **Destination Folder**: 
   - Default: `C:\app\[username]\product\21c\dbhomeXE`
   - Click "Next"
4. **Password**: 
   - Enter a strong password (e.g., `Oracle123`)
   - **IMPORTANT: Remember this password!**
   - Confirm password
   - Click "Next"
5. **Summary**: Review and click "Install"
6. **Installation Progress**: Wait 10-15 minutes
7. **Finish**: Click "Close"

### Step 4: Verify Installation

1. Open Command Prompt as Administrator
2. Check Oracle service:
```cmd
sc query OracleServiceXE
```

You should see: `STATE: 4 RUNNING`

---

## Part 3: Install Oracle Instant Client

### Step 1: Download Instant Client

1. Go to: https://www.oracle.com/database/technologies/instant-client/winx64-64-downloads.html
2. Download **"Basic Package"**: `instantclient-basic-windows.x64-21.x.x.x.zip`
3. Save to Downloads

### Step 2: Extract and Configure

1. Extract to: `C:\oracle\instantclient_21_x`
2. Add to System PATH:
   - Press `Win + X`, select "System"
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "System variables", find "Path"
   - Click "Edit"
   - Click "New"
   - Add: `C:\oracle\instantclient_21_x`
   - Click "OK" on all dialogs

### Step 3: Verify Instant Client

1. Open **NEW** Command Prompt (important!)
2. Type:
```cmd
echo %PATH%
```
You should see the instant client path

---

## Part 4: Install SQL Developer (Optional but Recommended)

### Step 1: Download SQL Developer

1. Go to: https://www.oracle.com/tools/downloads/sqldev-downloads.html
2. Download: **"Windows 64-bit with JDK 11 included"**
3. Extract to: `C:\oracle\sqldeveloper`

### Step 2: Run SQL Developer

1. Go to: `C:\oracle\sqldeveloper`
2. Double-click `sqldeveloper.exe`
3. First time: It will ask for Java path (already included)

---

## Part 5: Configure Oracle for ChatPoint

### Step 1: Connect to Oracle

1. Open Command Prompt
2. Connect as SYSTEM:
```cmd
sqlplus system/Oracle123@localhost:1521/XE
```

If you see `SQL>` prompt, you're connected! ✅

### Step 2: Create ChatPoint User

Copy and paste these commands one by one:

```sql
-- Create user
CREATE USER chatpoint IDENTIFIED BY chatpoint123;

-- Grant privileges
GRANT CONNECT TO chatpoint;
GRANT RESOURCE TO chatpoint;
GRANT CREATE SESSION TO chatpoint;
GRANT CREATE TABLE TO chatpoint;
GRANT CREATE SEQUENCE TO chatpoint;
GRANT CREATE TRIGGER TO chatpoint;
GRANT UNLIMITED TABLESPACE TO chatpoint;

-- Verify
SELECT username FROM dba_users WHERE username = 'CHATPOINT';

-- Exit
EXIT;
```

You should see: `CHATPOINT` in the output ✅

---

## Part 6: Install Python Dependencies

### Step 1: Open Command Prompt in Project Folder

1. Open File Explorer
2. Navigate to your `chatpoint-python` folder
3. Type `cmd` in the address bar and press Enter

### Step 2: Install Dependencies

```cmd
pip install -r requirements_all.txt
```

Wait for installation to complete (2-5 minutes)

---

## Part 7: Create Oracle Database

### Step 1: Verify Configuration

1. Open `init_db_oracle.py` in a text editor
2. Check these settings:
```python
ORACLE_CONFIG = {
    'user': 'chatpoint',
    'password': 'chatpoint123',
    'dsn': 'localhost:1521/XE',
    'encoding': 'UTF-8'
}
```

3. Open `app_oracle.py` and verify the same settings

### Step 2: Run Database Initialization

```cmd
python init_db_oracle.py
```

Expected output:
```
✅ Connected to Oracle Database
✅ Created users_seq sequence
✅ Created messages_seq sequence
✅ Created users table
✅ Created messages table
```

---

## Part 8: Run the Application

### Step 1: Start the Oracle Version

```cmd
python app_oracle.py
```

You should see:
```
🚀 Starting ChatPoint server with Oracle Database...
📡 Server running on http://localhost:5000
💬 Real-time chat enabled with WebSockets
🗄️  Using Oracle Database
```

### Step 2: Open in Browser

1. Open your web browser
2. Go to: http://localhost:5000
3. You should see the ChatPoint login page! 🎉

---

## Part 9: Test the Application

### Step 1: Register First User

1. Click "Register here"
2. Enter:
   - Name: Alice
   - Email: alice@test.com
   - Password: password123
3. Click "Create Account"

### Step 2: Open Second Browser

1. Open a different browser (or incognito window)
2. Go to: http://localhost:5000
3. Register second user:
   - Name: Bob
   - Email: bob@test.com
   - Password: password123

### Step 3: Start Chatting!

1. In Alice's browser: Click on "Bob" in contacts
2. Type a message and send
3. In Bob's browser: See the message appear instantly! ✨

---

## Part 10: View Database in SQL Developer

### Step 1: Create Connection

1. Open SQL Developer
2. Click green "+" icon (New Connection)
3. Enter:
   - Connection Name: ChatPoint
   - Username: chatpoint
   - Password: chatpoint123
   - Hostname: localhost
   - Port: 1521
   - Service name: XE
4. Click "Test"
5. Should show: "Status: Success" ✅
6. Click "Connect"

### Step 2: View Tables

1. Expand "CHATPOINT" in left panel
2. Expand "Tables"
3. You should see:
   - USERS
   - MESSAGES
4. Right-click "USERS" → "View Data"
5. You'll see Alice and Bob! 🎉

---

## Troubleshooting

### Issue: Oracle service not running

```cmd
net start OracleServiceXE
net start OracleXETNSListener
```

### Issue: Can't connect to Oracle

1. Check if Oracle is running:
```cmd
lsnrctl status
```

2. Should show: "The listener supports no services"
   Wait a few minutes and try again

### Issue: cx_Oracle error

```cmd
pip uninstall cx_Oracle
pip install cx_Oracle --upgrade
```

### Issue: TNS error

Try changing DSN to:
```python
'dsn': 'localhost:1521/XEPDB1'  # For Oracle 21c
```

---

## Quick Commands Reference

### Start Oracle Services
```cmd
net start OracleServiceXE
net start OracleXETNSListener
```

### Stop Oracle Services
```cmd
net stop OracleXETNSListener
net stop OracleServiceXE
```

### Connect to Oracle
```cmd
sqlplus chatpoint/chatpoint123@localhost:1521/XE
```

### Run Application
```cmd
python app_oracle.py
```

---

## Success Checklist

- [ ] Oracle Database XE installed
- [ ] Oracle Instant Client installed and in PATH
- [ ] SQL Developer installed (optional)
- [ ] ChatPoint user created in Oracle
- [ ] Python dependencies installed
- [ ] Oracle database tables created
- [ ] Application runs without errors
- [ ] Can register and login
- [ ] Can send messages
- [ ] SQL Developer connects successfully

---

**You're all set! Enjoy ChatPoint with Oracle Database!** 🎉
