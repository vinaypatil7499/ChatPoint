# ChatPoint - Complete Installation Guide
## Install Everything: Oracle, MySQL, SQLite + All Dependencies

---

## 🎯 What We'll Install

1. **Python Dependencies** (for all databases)
2. **SQLite** (built-in with Python)
3. **MySQL Server** + MySQL Workbench
4. **Oracle Database XE** + SQL Developer
5. **All ChatPoint Databases**

---

## Part 1: Install Python Dependencies

### Step 1: Install All Dependencies at Once

```bash
# Install all dependencies for all database versions
pip install Flask==3.0.0
pip install Flask-SocketIO==5.3.5
pip install Flask-Login==0.6.3
pip install python-socketio==5.10.0
pip install python-engineio==4.8.0
pip install Werkzeug==3.0.1
pip install eventlet==0.33.3
pip install mysql-connector-python==8.2.0
pip install cx_Oracle==8.3.0
```

**Or use the combined requirements file:**

```bash
pip install -r requirements_all.txt
```

---

## Part 2: Install MySQL

### Windows

**Step 1: Download MySQL Installer**
- Go to: https://dev.mysql.com/downloads/installer/
- Download: `mysql-installer-community-8.x.x.msi`

**Step 2: Run Installer**
1. Choose "Custom" installation
2. Select:
   - MySQL Server 8.x
   - MySQL Workbench 8.x
   - MySQL Shell (optional)
3. Click "Execute" to install

**Step 3: Configure MySQL Server**
1. Choose "Development Computer"
2. Set root password (remember this!)
3. Create Windows Service (check "Start at System Startup")
4. Click "Execute"

**Step 4: Verify Installation**
```bash
# Check if MySQL is running
net start | findstr MySQL

# Connect to MySQL
mysql -u root -p
```

### Mac

```bash
# Install using Homebrew
brew install mysql

# Start MySQL
brew services start mysql

# Secure installation
mysql_secure_installation

# Install MySQL Workbench
brew install --cask mysqlworkbench
```

### Linux (Ubuntu/Debian)

```bash
# Update package list
sudo apt update

# Install MySQL Server
sudo apt install mysql-server

# Start MySQL
sudo systemctl start mysql
sudo systemctl enable mysql

# Secure installation
sudo mysql_secure_installation

# Install MySQL Workbench
sudo apt install mysql-workbench
```

---

## Part 3: Install Oracle Database XE

### Windows

**Step 1: Download Oracle Database XE**
- Go to: https://www.oracle.com/database/technologies/xe-downloads.html
- Download: Oracle Database 21c Express Edition for Windows x64
- You'll need an Oracle account (free to create)

**Step 2: Install Oracle Database XE**
1. Run the installer: `OracleXE213_Win64.zip`
2. Extract and run `setup.exe`
3. Accept license agreement
4. Set password for SYS and SYSTEM users (remember this!)
5. Wait for installation (takes 10-15 minutes)

**Step 3: Install Oracle Instant Client**
- Download from: https://www.oracle.com/database/technologies/instant-client/winx64-64-downloads.html
- Download "Basic Package"
- Extract to: `C:\oracle\instantclient_21_x`
- Add to PATH:
  ```bash
  setx PATH "%PATH%;C:\oracle\instantclient_21_x"
  ```

**Step 4: Install SQL Developer**
- Download from: https://www.oracle.com/tools/downloads/sqldev-downloads.html
- Extract and run `sqldeveloper.exe`

**Step 5: Verify Installation**
```bash
# Check Oracle service
net start | findstr Oracle

# Connect to Oracle
sqlplus system/your_password@XE
```

### Mac (Using Docker - Recommended)

```bash
# Pull Oracle XE image
docker pull container-registry.oracle.com/database/express:latest

# Run Oracle XE
docker run -d \
  --name oracle-xe \
  -p 1521:1521 \
  -p 5500:5500 \
  -e ORACLE_PWD=YourPassword123 \
  container-registry.oracle.com/database/express:latest

# Wait for startup (check logs)
docker logs -f oracle-xe

# When you see "DATABASE IS READY TO USE", it's ready!

# Install SQL Developer
brew install --cask oracle-sqldeveloper
```

### Linux (Ubuntu/Debian)

**Using Docker (Recommended):**
```bash
# Install Docker
sudo apt install docker.io
sudo systemctl start docker

# Pull and run Oracle XE
sudo docker pull container-registry.oracle.com/database/express:latest
sudo docker run -d \
  --name oracle-xe \
  -p 1521:1521 \
  -p 5500:5500 \
  -e ORACLE_PWD=YourPassword123 \
  container-registry.oracle.com/database/express:latest

# Check logs
sudo docker logs -f oracle-xe
```

**Native Installation:**
```bash
# Download Oracle XE for Linux
# Follow Oracle's installation guide for your distribution
```

---

## Part 4: Create All Databases

### Step 1: Create SQLite Database

```bash
cd chatpoint-python
python init_db.py
```

**Expected Output:**
```
✅ Database initialized successfully!
📊 Tables created:
   - users
   - messages
```

### Step 2: Create MySQL Database

**Configure credentials first:**

Edit `init_db_mysql.py` and `app_mysql.py`:
```python
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',  # Change this!
    'port': 3306
}
```

**Run initialization:**
```bash
python init_db_mysql.py
```

**Expected Output:**
```
✅ MySQL connection successful!
✅ Database 'chatpoint' created successfully!
✅ Table 'users' created successfully!
✅ Table 'messages' created successfully!
```

### Step 3: Create Oracle Database

**Configure credentials first:**

Edit `init_db_oracle.py` and `app_oracle.py`:
```python
ORACLE_CONFIG = {
    'user': 'chatpoint',
    'password': 'chatpoint123',
    'dsn': 'localhost:1521/XE',  # or XEPDB1 for 21c
    'encoding': 'UTF-8'
}
```

**Create Oracle user (as SYSTEM):**
```bash
sqlplus system/YOUR_ORACLE_PASSWORD@XE
```

Run these SQL commands:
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

**Run initialization:**
```bash
python init_db_oracle.py
```

**Expected Output:**
```
✅ Connected to Oracle Database
✅ Created users_seq sequence
✅ Created messages_seq sequence
✅ Created users table
✅ Created messages table
```

---

## Part 5: Verify All Installations

### Test SQLite
```bash
python app.py
# Open: http://localhost:5000
# Press Ctrl+C to stop
```

### Test MySQL
```bash
python app_mysql.py
# Open: http://localhost:5000
# Press Ctrl+C to stop
```

### Test Oracle
```bash
python app_oracle.py
# Open: http://localhost:5000
# Press Ctrl+C to stop
```

---

## Part 6: Connect GUI Tools

### MySQL Workbench

1. Open MySQL Workbench
2. Click "+" next to "MySQL Connections"
3. Enter:
   - Connection Name: ChatPoint MySQL
   - Hostname: localhost
   - Port: 3306
   - Username: root
   - Password: (your MySQL password)
4. Test Connection → OK
5. Double-click to connect
6. View `chatpoint` database

### SQL Developer (Oracle)

1. Open SQL Developer
2. Click "+" to create new connection
3. Enter:
   - Connection Name: ChatPoint Oracle
   - Username: chatpoint
   - Password: chatpoint123
   - Hostname: localhost
   - Port: 1521
   - Service name: XE (or XEPDB1 for 21c)
4. Test → Success
5. Connect
6. View tables under CHATPOINT schema

---

## Quick Installation Script

### Windows (PowerShell)

Save as `install_all.ps1`:

```powershell
# Install Python dependencies
Write-Host "Installing Python dependencies..." -ForegroundColor Green
pip install -r requirements_all.txt

# Create SQLite database
Write-Host "`nCreating SQLite database..." -ForegroundColor Green
python init_db.py

# Create MySQL database (if MySQL is installed)
Write-Host "`nCreating MySQL database..." -ForegroundColor Green
python init_db_mysql.py

# Create Oracle database (if Oracle is installed)
Write-Host "`nCreating Oracle database..." -ForegroundColor Green
python init_db_oracle.py

Write-Host "`n✅ All databases created!" -ForegroundColor Green
Write-Host "`nRun one of these commands:" -ForegroundColor Yellow
Write-Host "  python app.py          # SQLite" -ForegroundColor Cyan
Write-Host "  python app_mysql.py    # MySQL" -ForegroundColor Cyan
Write-Host "  python app_oracle.py   # Oracle" -ForegroundColor Cyan
```

Run:
```powershell
powershell -ExecutionPolicy Bypass -File install_all.ps1
```

### Mac/Linux (Bash)

Save as `install_all.sh`:

```bash
#!/bin/bash

echo "Installing Python dependencies..."
pip3 install -r requirements_all.txt

echo -e "\nCreating SQLite database..."
python3 init_db.py

echo -e "\nCreating MySQL database..."
python3 init_db_mysql.py

echo -e "\nCreating Oracle database..."
python3 init_db_oracle.py

echo -e "\n✅ All databases created!"
echo -e "\nRun one of these commands:"
echo "  python3 app.py          # SQLite"
echo "  python3 app_mysql.py    # MySQL"
echo "  python3 app_oracle.py   # Oracle"
```

Run:
```bash
chmod +x install_all.sh
./install_all.sh
```

---

## Troubleshooting

### Python Dependencies

**Issue:** pip not found
```bash
# Windows
python -m pip install --upgrade pip

# Mac/Linux
python3 -m pip install --upgrade pip
```

### MySQL

**Issue:** Can't connect to MySQL
```bash
# Windows
net start MySQL80

# Mac
brew services start mysql

# Linux
sudo systemctl start mysql
```

**Issue:** Access denied
- Check username and password
- Reset root password if needed

### Oracle

**Issue:** ORA-12154: TNS:could not resolve
- Check DSN format: `localhost:1521/XE`
- For Oracle 21c, try: `localhost:1521/XEPDB1`

**Issue:** DPI-1047: Cannot locate Oracle Client
- Install Oracle Instant Client
- Add to PATH environment variable

**Issue:** Oracle service not running
```bash
# Windows
net start OracleServiceXE

# Docker
docker start oracle-xe
```

---

## System Requirements

### Minimum
- **RAM:** 4GB (8GB recommended)
- **Disk:** 20GB free space
- **OS:** Windows 10+, macOS 10.14+, Ubuntu 18.04+
- **Python:** 3.8+

### For All Three Databases
- **RAM:** 8GB (16GB recommended)
- **Disk:** 30GB free space
- MySQL: ~500MB
- Oracle XE: ~3GB
- SQLite: ~10MB

---

## Installation Time Estimates

- **Python Dependencies:** 2-5 minutes
- **MySQL:** 10-15 minutes
- **Oracle XE:** 20-30 minutes
- **Database Creation:** 2-5 minutes each
- **Total:** 45-60 minutes

---

## Post-Installation Checklist

- [ ] Python dependencies installed
- [ ] SQLite database created
- [ ] MySQL Server installed and running
- [ ] MySQL database created
- [ ] MySQL Workbench connected
- [ ] Oracle Database XE installed and running
- [ ] Oracle Instant Client installed
- [ ] Oracle database created
- [ ] SQL Developer connected
- [ ] All three apps tested (app.py, app_mysql.py, app_oracle.py)

---

## Quick Reference

### Start Services

**MySQL:**
```bash
# Windows
net start MySQL80

# Mac
brew services start mysql

# Linux
sudo systemctl start mysql
```

**Oracle:**
```bash
# Windows
net start OracleServiceXE

# Docker
docker start oracle-xe
```

### Run Applications

```bash
python app.py          # SQLite
python app_mysql.py    # MySQL
python app_oracle.py   # Oracle
```

### Access URLs

- Application: http://localhost:5000
- Oracle EM Express: https://localhost:5500/em (if enabled)

---

## Next Steps

1. ✅ Complete installation
2. ✅ Test all three versions
3. ✅ Connect GUI tools
4. ✅ Register test users
5. ✅ Start chatting!

---

**Congratulations! You now have all three database versions of ChatPoint installed!** 🎉

Choose the one you want to use and start developing! 🚀
