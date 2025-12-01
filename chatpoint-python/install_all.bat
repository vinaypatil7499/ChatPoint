@echo off
REM ChatPoint - Windows Installation Script
REM This will install all dependencies and create all databases

echo ========================================
echo   ChatPoint - Complete Installation
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo Step 1: Installing Python dependencies...
echo.
pip install -r requirements_all.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Creating Databases
echo ========================================
echo.

REM Create SQLite database
echo Step 2: Creating SQLite database...
python init_db.py
if errorlevel 1 (
    echo WARNING: SQLite database creation failed
) else (
    echo SUCCESS: SQLite database created
)

echo.
echo Step 3: Creating MySQL database...
echo.
echo IMPORTANT: Make sure MySQL is running!
echo Have you configured MySQL credentials in init_db_mysql.py? (Y/N)
set /p mysql_ready=
if /i "%mysql_ready%"=="Y" (
    python init_db_mysql.py
    if errorlevel 1 (
        echo WARNING: MySQL database creation failed
    ) else (
        echo SUCCESS: MySQL database created
    )
) else (
    echo SKIPPED: MySQL database creation
    echo Configure credentials and run: python init_db_mysql.py
)

echo.
echo Step 4: Creating Oracle database...
echo.
echo IMPORTANT: Make sure Oracle Database is running!
echo Have you configured Oracle credentials in init_db_oracle.py? (Y/N)
set /p oracle_ready=
if /i "%oracle_ready%"=="Y" (
    python init_db_oracle.py
    if errorlevel 1 (
        echo WARNING: Oracle database creation failed
    ) else (
        echo SUCCESS: Oracle database created
    )
) else (
    echo SKIPPED: Oracle database creation
    echo Configure credentials and run: python init_db_oracle.py
)

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo Run your application:
echo   python app.py          (SQLite)
echo   python app_mysql.py    (MySQL)
echo   python app_oracle.py   (Oracle)
echo.
echo Access at: http://localhost:5000
echo.
pause
