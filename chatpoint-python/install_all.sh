#!/bin/bash
# ChatPoint - Mac/Linux Installation Script
# This will install all dependencies and create all databases

echo "========================================"
echo "  ChatPoint - Complete Installation"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "✅ Python version:"
python3 --version
echo ""

echo "Step 1: Installing Python dependencies..."
echo ""
pip3 install -r requirements_all.txt
if [ $? -ne 0 ]; then
    echo "❌ ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "========================================"
echo "  Creating Databases"
echo "========================================"
echo ""

# Create SQLite database
echo "Step 2: Creating SQLite database..."
python3 init_db.py
if [ $? -eq 0 ]; then
    echo "✅ SUCCESS: SQLite database created"
else
    echo "⚠️  WARNING: SQLite database creation failed"
fi

echo ""
echo "Step 3: Creating MySQL database..."
echo ""
echo "IMPORTANT: Make sure MySQL is running!"
echo "Have you configured MySQL credentials in init_db_mysql.py? (y/n)"
read mysql_ready
if [ "$mysql_ready" = "y" ] || [ "$mysql_ready" = "Y" ]; then
    python3 init_db_mysql.py
    if [ $? -eq 0 ]; then
        echo "✅ SUCCESS: MySQL database created"
    else
        echo "⚠️  WARNING: MySQL database creation failed"
    fi
else
    echo "⏭️  SKIPPED: MySQL database creation"
    echo "Configure credentials and run: python3 init_db_mysql.py"
fi

echo ""
echo "Step 4: Creating Oracle database..."
echo ""
echo "IMPORTANT: Make sure Oracle Database is running!"
echo "Have you configured Oracle credentials in init_db_oracle.py? (y/n)"
read oracle_ready
if [ "$oracle_ready" = "y" ] || [ "$oracle_ready" = "Y" ]; then
    python3 init_db_oracle.py
    if [ $? -eq 0 ]; then
        echo "✅ SUCCESS: Oracle database created"
    else
        echo "⚠️  WARNING: Oracle database creation failed"
    fi
else
    echo "⏭️  SKIPPED: Oracle database creation"
    echo "Configure credentials and run: python3 init_db_oracle.py"
fi

echo ""
echo "========================================"
echo "  Installation Complete!"
echo "========================================"
echo ""
echo "Run your application:"
echo "  python3 app.py          (SQLite)"
echo "  python3 app_mysql.py    (MySQL)"
echo "  python3 app_oracle.py   (Oracle)"
echo ""
echo "Access at: http://localhost:5000"
echo ""
