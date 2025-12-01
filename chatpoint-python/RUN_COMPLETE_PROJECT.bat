@echo off
REM ChatPoint - Complete Project Runner
REM This will help you run the entire project with any database

color 0B
title ChatPoint - Complete Project Runner

:MENU
cls
echo ========================================
echo   ChatPoint - Complete Project
echo ========================================
echo.
echo Choose which version to run:
echo.
echo 1. SQLite (Simplest - No setup needed)
echo 2. MySQL (Requires MySQL Server)
echo 3. Oracle (Requires Oracle Database)
echo 4. Install ALL dependencies
echo 5. Create ALL databases
echo 6. View project status
echo 7. Exit
echo.
set /p choice=Enter your choice (1-7): 

if "%choice%"=="1" goto SQLITE
if "%choice%"=="2" goto MYSQL
if "%choice%"=="3" goto ORACLE
if "%choice%"=="4" goto INSTALL
if "%choice%"=="5" goto CREATE_ALL
if "%choice%"=="6" goto STATUS
if "%choice%"=="7" goto END

echo Invalid choice!
timeout /t 2 >nul
goto MENU

:SQLITE
cls
echo ========================================
echo   Running ChatPoint with SQLite
echo ========================================
echo.
echo Checking if database exists...
if not exist database.db (
    echo Database not found. Creating...
    python init_db.py
    if errorlevel 1 (
        echo ERROR: Failed to create database
        pause
        goto MENU
    )
)
echo.
echo Starting application...
echo.
echo Open your browser and go to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py
pause
goto MENU

:MYSQL
cls
echo ========================================
echo   Running ChatPoint with MySQL
echo ========================================
echo.
echo Checking MySQL connection...
python -c "import mysql.connector; mysql.connector.connect(host='localhost', user='root')" 2>nul
if errorlevel 1 (
    echo ERROR: Cannot connect to MySQL
    echo.
    echo Please make sure:
    echo 1. MySQL Server is installed
    echo 2. MySQL service is running: net start MySQL80
    echo 3. Credentials in app_mysql.py are correct
    echo.
    pause
    goto MENU
)
echo MySQL is accessible!
echo.
echo Starting application...
echo.
echo Open your browser and go to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
python app_mysql.py
pause
goto MENU

:ORACLE
cls
echo ========================================
echo   Running ChatPoint with Oracle
echo ========================================
echo.
echo Checking Oracle connection...
sc query OracleServiceXE | findstr "RUNNING" >nul
if errorlevel 1 (
    echo Oracle service is not running!
    echo Starting Oracle service...
    net start OracleServiceXE
    timeout /t 5 >nul
)
echo.
echo Starting application...
echo.
echo Open your browser and go to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
python app_oracle.py
pause
goto MENU

:INSTALL
cls
echo ========================================
echo   Installing ALL Dependencies
echo ========================================
echo.
echo This will install dependencies for:
echo - SQLite (built-in)
echo - MySQL
echo - Oracle
echo.
echo Installing...
pip install -r requirements_all.txt
if errorlevel 1 (
    echo ERROR: Installation failed
    pause
    goto MENU
)
echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
pause
goto MENU

:CREATE_ALL
cls
echo ========================================
echo   Creating ALL Databases
echo ========================================
echo.

echo Creating SQLite database...
python init_db.py
if errorlevel 1 (
    echo WARNING: SQLite creation failed
) else (
    echo SUCCESS: SQLite database created
)
echo.

echo Creating MySQL database...
echo (Make sure MySQL is running and configured)
python init_db_mysql.py
if errorlevel 1 (
    echo WARNING: MySQL creation failed or skipped
) else (
    echo SUCCESS: MySQL database created
)
echo.

echo Creating Oracle database...
echo (Make sure Oracle is running and configured)
python init_db_oracle.py
if errorlevel 1 (
    echo WARNING: Oracle creation failed or skipped
) else (
    echo SUCCESS: Oracle database created
)
echo.

echo ========================================
echo   Database Creation Complete!
echo ========================================
echo.
pause
goto MENU

:STATUS
cls
echo ========================================
echo   Project Status
echo ========================================
echo.

echo Python Version:
python --version
echo.

echo Installed Packages:
pip list | findstr "Flask mysql cx_Oracle"
echo.

echo Database Files:
if exist database.db (
    echo [OK] SQLite: database.db exists
) else (
    echo [--] SQLite: database.db not found
)
echo.

echo MySQL Status:
sc query MySQL80 2>nul | findstr "RUNNING" >nul
if errorlevel 1 (
    echo [--] MySQL: Not running or not installed
) else (
    echo [OK] MySQL: Running
)
echo.

echo Oracle Status:
sc query OracleServiceXE 2>nul | findstr "RUNNING" >nul
if errorlevel 1 (
    echo [--] Oracle: Not running or not installed
) else (
    echo [OK] Oracle: Running
)
echo.

echo ========================================
pause
goto MENU

:END
cls
echo.
echo Thank you for using ChatPoint!
echo.
echo Documentation:
echo - README.md - Project overview
echo - START_ORACLE_NOW.md - Oracle installation
echo - QUICK_INSTALL_ALL.md - Quick setup guide
echo.
timeout /t 3
exit
