import mysql.connector
from mysql.connector import Error

# MySQL Configuration
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',              # Change to your MySQL username
    'password': 'your_password',  # Change to your MySQL password
    'port': 3306
}

def create_database():
    """Create the ChatPoint database"""
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor()
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS chatpoint")
        print("✅ Database 'chatpoint' created successfully!")
        
        cursor.close()
        conn.close()
        
    except Error as e:
        print(f"❌ Error creating database: {e}")
        return False
    
    return True

def create_tables():
    """Create tables in the ChatPoint database"""
    try:
        # Connect to the chatpoint database
        config = MYSQL_CONFIG.copy()
        config['database'] = 'chatpoint'
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                profile_image VARCHAR(255) DEFAULT 'default.png',
                last_seen TIMESTAMP NULL DEFAULT NULL,
                is_online BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_email (email),
                INDEX idx_is_online (is_online)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        ''')
        print("✅ Table 'users' created successfully!")
        
        # Create messages table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS messages (
                id INT AUTO_INCREMENT PRIMARY KEY,
                sender_id INT NOT NULL,
                receiver_id INT NOT NULL,
                message_text TEXT,
                file_url VARCHAR(500),
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_read BOOLEAN DEFAULT FALSE,
                FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE,
                INDEX idx_sender (sender_id),
                INDEX idx_receiver (receiver_id),
                INDEX idx_timestamp (timestamp DESC),
                INDEX idx_conversation (sender_id, receiver_id, timestamp)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        ''')
        print("✅ Table 'messages' created successfully!")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("\n📊 Database schema created successfully!")
        print("\n🚀 You can now run: python app_mysql.py")
        
    except Error as e:
        print(f"❌ Error creating tables: {e}")
        return False
    
    return True

def test_connection():
    """Test MySQL connection"""
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        if conn.is_connected():
            print("✅ MySQL connection successful!")
            cursor = conn.cursor()
            cursor.execute("SELECT VERSION()")
            version = cursor.fetchone()
            print(f"📌 MySQL version: {version[0]}")
            cursor.close()
            conn.close()
            return True
    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        print("\n💡 Tips:")
        print("   1. Make sure MySQL is running")
        print("   2. Check your username and password in this file")
        print("   3. Verify MySQL is listening on port 3306")
        return False

def main():
    print("=" * 50)
    print("  ChatPoint - MySQL Database Initialization")
    print("=" * 50)
    print()
    
    # Test connection
    print("🔍 Testing MySQL connection...")
    if not test_connection():
        return
    
    print()
    
    # Create database
    print("📦 Creating database...")
    if not create_database():
        return
    
    print()
    
    # Create tables
    print("📋 Creating tables...")
    if not create_tables():
        return
    
    print()
    print("=" * 50)
    print("  ✨ Setup Complete!")
    print("=" * 50)
    print()
    print("Next steps:")
    print("1. Update MySQL credentials in app_mysql.py")
    print("2. Run: python app_mysql.py")
    print("3. Open: http://localhost:5000")
    print()

if __name__ == '__main__':
    main()
