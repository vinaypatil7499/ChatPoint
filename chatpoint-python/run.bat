@echo off
echo ========================================
echo    ChatPoint - Real-Time Messenger
echo ========================================
echo.

REM Check if database exists
if not exist database.db (
    echo Database not found. Initializing...
    python init_db.py
    echo.
)

echo Starting ChatPoint server...
echo.
echo Open your browser and go to: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
