#!/bin/bash

echo "========================================"
echo "   ChatPoint - Real-Time Messenger"
echo "========================================"
echo ""

# Check if database exists
if [ ! -f database.db ]; then
    echo "Database not found. Initializing..."
    python3 init_db.py
    echo ""
fi

echo "Starting ChatPoint server..."
echo ""
echo "Open your browser and go to: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py
