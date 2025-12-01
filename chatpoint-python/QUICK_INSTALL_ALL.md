# Quick Install - All Databases

## 🚀 Install Everything in One Go!

This guide will help you install Oracle Database, all dependencies, and create all three databases.

---

## Option 1: Automated Installation (Recommended)

### Windows

```bash
# Run the automated installer
install_all.bat
```

### Mac/Linux

```bash
# Make script executable
chmod +x install_all.sh

# Run the automated installer
./install_all.sh
```

### Python Script (All Platforms)

```bash
python install_all_databases.py
```

---

## Option 2: Manual Step-by-Step

### Step 1: Install All Python Dependencies

```bash
pip install -r requirements_all.txt
```

This installs everything for SQLite, MySQL, and Oracle at once!

### Step 2: Install Database Servers

**MySQL:**
- Download: https://dev.mysql.com/downloads/installer/
- Install MySQL Server + MySQL Workbench
- Set root password

**Oracle:**
- Download: https://www.oracle.com/database/technologies/xe-downloads.html
- Install Oracle Database XE
- Set SYSTEM password
- Install Oracle Instant Client

### Step 3: Create All Databases

**SQLite (No configuration needed):**
```bash
python init_db.py
```

**MySQL (Configure credentials first):**

Edit `init_db_mysql.py` and `app_mysql.py`:
```python
MYSQL_CONFIG = {
    'user': 'root',
    'password': 'YOUR_PASSWORD',  # Change this!
}
```

Then run:
```bash
python init_db_mysql.py
```

**Oracle (Create user first):**

Connect as SYSTEM:
```bash
sqlplus system/YOUR_PASSWORD@XE
```

Create user:
```sql
CREATE USER chatpoint IDENTIFIED BY chatpoint123;
GRANT CONNECT, RESOURCE TO chatpoint;
GRANT CREATE SESSION TO chatpoint;
GRANT CREATE TABLE TO chatpoint;
GRANT CREATE SEQUENCE TO chatpoint;
GRANT CREATE TRIGGER TO chatpoint;
GRANT UNLIMITED TABLESPACE TO chatpoint;
EXIT;
```

Edit `init_db_oracle.py` and `app_oracle.py`:
```python
ORACLE_CONFIG = {
    'user': 'chatpoint',
    'password': 'chatpoint123',
    'dsn': 'localhost:1521/XE',
}
```

Then run:
```bash
python init_db_oracle.py
```

---

## Step 4: Test All Versions

### Test SQLite
```bash
python app.py
```
Open: http://localhost:5000
Press Ctrl+C to stop

### Test MySQL
```bash
python app_mysql.py
```
Open: http://localhost:5000
Press Ctrl+C to stop

### Test Oracle
```bash
python app_oracle.py
```
Open: http://localhost:5000
Press Ctrl+C to stop

---

## Quick Reference

### All Dependencies at Once
```bash
pip install -r requirements_all.txt
```

### Create All Databases
```bash
python init_db.py          # SQLite
python init_db_mysql.py    # MySQL
python init_db_oracle.py   # Oracle
```

### Run Applications
```bash
python app.py          # SQLite
python app_mysql.py    # MySQL
python app_oracle.py   # Oracle
```

---

## Troubleshooting

### Dependencies Installation Failed

```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Try again
pip install -r requirements_all.txt
```

### MySQL Not Running

```bash
# Windows
net start MySQL80

# Mac
brew services start mysql

# Linux
sudo systemctl start mysql
```

### Oracle Not Running

```bash
# Windows
net start OracleServiceXE

# Docker
docker start oracle-xe
```

### cx_Oracle Installation Failed

**Windows:**
1. Install Oracle Instant Client
2. Add to PATH: `C:\oracle\instantclient_21_x`
3. Restart terminal
4. Try again: `pip install cx_Oracle`

**Mac/Linux:**
```bash
# Install dependencies
# Mac
brew install oracle-instantclient

# Linux
sudo apt-get install libaio1
```

---

## What Gets Installed

### Python Packages
- Flask (web framework)
- Flask-SocketIO (real-time)
- Flask-Login (authentication)
- mysql-connector-python (MySQL driver)
- cx_Oracle (Oracle driver)
- And more...

### Databases
- SQLite (built-in, no server needed)
- MySQL Server (if you install it)
- Oracle Database XE (if you install it)

### GUI Tools
- MySQL Workbench (for MySQL)
- SQL Developer (for Oracle)
- DB Browser for SQLite (optional)

---

## Installation Time

- **Dependencies:** 2-5 minutes
- **MySQL:** 10-15 minutes
- **Oracle:** 20-30 minutes
- **Database Creation:** 2-5 minutes each
- **Total:** 45-60 minutes

---

## Verification Checklist

After installation, verify:

- [ ] `pip list` shows all packages
- [ ] `python init_db.py` creates database.db
- [ ] `python app.py` runs without errors
- [ ] MySQL Workbench connects to chatpoint database
- [ ] `python app_mysql.py` runs without errors
- [ ] SQL Developer connects to chatpoint schema
- [ ] `python app_oracle.py` runs without errors
- [ ] http://localhost:5000 loads in browser

---

## Next Steps

1. ✅ Install everything
2. ✅ Create all databases
3. ✅ Test all versions
4. ✅ Choose your favorite
5. ✅ Start developing!

---

## Need Help?

- **Full Guide:** See `COMPLETE_INSTALLATION_GUIDE.md`
- **MySQL Help:** See `MYSQL_SETUP.md`
- **Oracle Help:** See `ORACLE_SETUP.md`
- **Comparison:** See `DATABASE_COMPARISON.md`

---

**Ready to install? Run the automated installer!** 🚀

```bash
# Windows
install_all.bat

# Mac/Linux
./install_all.sh

# Or Python
python install_all_databases.py
```
