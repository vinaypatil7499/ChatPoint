@echo off
REM ChatPoint - Oracle Installation Helper for Windows
REM This script will guide you through the installation

color 0A
echo ========================================
echo   ChatPoint - Oracle Installation
echo ========================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: Please run this script as Administrator!
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

echo Step 1: Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo.

echo Step 2: Checking Oracle Database...
sc query OracleServiceXE >nul 2>&1
if errorlevel 1 (
    echo.
    echo ========================================
    echo   Oracle Database NOT Installed
    echo ========================================
    echo.
    echo Please install Oracle Database XE first:
    echo.
    echo 1. Download from: https://www.oracle.com/database/technologies/xe-downloads.html
    echo 2. Download: Oracle Database 21c Express Edition for Windows x64
    echo 3. Extract and run setup.exe as Administrator
    echo 4. Set password (remember it!)
    echo 5. Wait for installation to complete
    echo.
    echo After installation, run this script again.
    echo.
    pause
    exit /b 1
)

echo Oracle Database is installed!
sc query OracleServiceXE | findstr "RUNNING"
if errorlevel 1 (
    echo Starting Oracle service...
    net start OracleServiceXE
    timeout /t 5 >nul
)
echo.

echo Step 3: Checking Oracle Instant Client...
where sqlplus >nul 2>&1
if errorlevel 1 (
    echo.
    echo ========================================
    echo   Oracle Instant Client NOT Found
    echo ========================================
    echo.
    echo Please install Oracle Instant Client:
    echo.
    echo 1. Download from: https://www.oracle.com/database/technologies/instant-client/winx64-64-downloads.html
    echo 2. Download: Basic Package
    echo 3. Extract to: C:\oracle\instantclient_21_x
    echo 4. Add to PATH environment variable
    echo 5. Restart this script
    echo.
    pause
    exit /b 1
)
echo Oracle Instant Client found!
echo.

echo Step 4: Installing Python dependencies...
pip install -r requirements_all.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo Step 5: Creating Oracle user...
echo.
echo IMPORTANT: You need to create the Oracle user first!
echo.
echo Please enter your Oracle SYSTEM password:
set /p ORACLE_PASS=Password: 

echo.
echo Creating chatpoint user...
echo CREATE USER chatpoint IDENTIFIED BY chatpoint123; > temp_create_user.sql
echo GRANT CONNECT, RESOURCE TO chatpoint; >> temp_create_user.sql
echo GRANT CREATE SESSION TO chatpoint; >> temp_create_user.sql
echo GRANT CREATE TABLE TO chatpoint; >> temp_create_user.sql
echo GRANT CREATE SEQUENCE TO chatpoint; >> temp_create_user.sql
echo GRANT CREATE TRIGGER TO chatpoint; >> temp_create_user.sql
echo GRANT UNLIMITED TABLESPACE TO chatpoint; >> temp_create_user.sql
echo EXIT; >> temp_create_user.sql

sqlplus system/%ORACLE_PASS%@localhost:1521/XE @temp_create_user.sql
del temp_create_user.sql

if errorlevel 1 (
    echo.
    echo WARNING: User creation may have failed
    echo The user might already exist, which is OK
    echo.
)

echo.
echo Step 6: Creating Oracle database tables...
python init_db_oracle.py
if errorlevel 1 (
    echo ERROR: Failed to create database tables
    echo.
    echo Please check:
    echo 1. Oracle is running
    echo 2. Credentials in init_db_oracle.py are correct
    echo 3. User 'chatpoint' exists
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo Oracle Database: READY
echo ChatPoint Database: CREATED
echo.
echo To start the application:
echo   python app_oracle.py
echo.
echo Then open: http://localhost:5000
echo.
echo Press any key to start the application now...
pause >nul

echo.
echo Starting ChatPoint with Oracle Database...
echo.
python app_oracle.py
