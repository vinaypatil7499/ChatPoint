import cx_Oracle

# Oracle Database Configuration
ORACLE_CONFIG = {
    'user': 'chatpoint',           # Change to your Oracle username
    'password': 'chatpoint123',    # Change to your Oracle password
    'dsn': 'localhost:1521/XE',    # Change to your Oracle DSN (host:port/service_name)
    'encoding': 'UTF-8'
}

def create_user_and_schema():
    """Create Oracle user and grant privileges (run as SYSTEM/SYS)"""
    print("=" * 60)
    print("  Step 1: Create Oracle User (Run as SYSTEM)")
    print("=" * 60)
    print()
    print("Connect to Oracle as SYSTEM and run these commands:")
    print()
    print("sqlplus system/password@XE")
    print()
    print("-- Create user")
    print("CREATE USER chatpoint IDENTIFIED BY chatpoint123;")
    print()
    print("-- Grant privileges")
    print("GRANT CONNECT, RESOURCE TO chatpoint;")
    print("GRANT CREATE SESSION TO chatpoint;")
    print("GRANT CREATE TABLE TO chatpoint;")
    print("GRANT CREATE SEQUENCE TO chatpoint;")
    print("GRANT CREATE TRIGGER TO chatpoint;")
    print("GRANT UNLIMITED TABLESPACE TO chatpoint;")
    print()
    print("-- Exit")
    print("EXIT;")
    print()
    print("=" * 60)
    print()

def create_tables():
    """Create tables in the ChatPoint schema"""
    try:
        print("=" * 60)
        print("  Step 2: Creating Tables")
        print("=" * 60)
        print()
        
        # Connect to Oracle
        conn = cx_Oracle.connect(**ORACLE_CONFIG)
        cursor = conn.cursor()
        
        print("✅ Connected to Oracle Database")
        
        # Drop existing tables (if any)
        try:
            cursor.execute('DROP TABLE messages CASCADE CONSTRAINTS')
            print("   Dropped existing messages table")
        except:
            pass
        
        try:
            cursor.execute('DROP TABLE users CASCADE CONSTRAINTS')
            print("   Dropped existing users table")
        except:
            pass
        
        try:
            cursor.execute('DROP SEQUENCE users_seq')
            cursor.execute('DROP SEQUENCE messages_seq')
        except:
            pass
        
        # Create sequences for auto-increment
        cursor.execute('''
            CREATE SEQUENCE users_seq
            START WITH 1
            INCREMENT BY 1
            NOCACHE
            NOCYCLE
        ''')
        print("✅ Created users_seq sequence")
        
        cursor.execute('''
            CREATE SEQUENCE messages_seq
            START WITH 1
            INCREMENT BY 1
            NOCACHE
            NOCYCLE
        ''')
        print("✅ Created messages_seq sequence")
        
        # Create users table
        cursor.execute('''
            CREATE TABLE users (
                id NUMBER PRIMARY KEY,
                name VARCHAR2(100) NOT NULL,
                email VARCHAR2(100) UNIQUE NOT NULL,
                password VARCHAR2(255) NOT NULL,
                profile_image VARCHAR2(255) DEFAULT 'default.png',
                last_seen TIMESTAMP,
                is_online NUMBER(1) DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        print("✅ Created users table")
        
        # Create trigger for users auto-increment
        cursor.execute('''
            CREATE OR REPLACE TRIGGER users_bir
            BEFORE INSERT ON users
            FOR EACH ROW
            BEGIN
                IF :NEW.id IS NULL THEN
                    SELECT users_seq.NEXTVAL INTO :NEW.id FROM DUAL;
                END IF;
            END;
        ''')
        print("✅ Created users auto-increment trigger")
        
        # Create messages table
        cursor.execute('''
            CREATE TABLE messages (
                id NUMBER PRIMARY KEY,
                sender_id NUMBER NOT NULL,
                receiver_id NUMBER NOT NULL,
                message_text CLOB,
                file_url VARCHAR2(500),
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_read NUMBER(1) DEFAULT 0,
                CONSTRAINT fk_sender FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                CONSTRAINT fk_receiver FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE
            )
        ''')
        print("✅ Created messages table")
        
        # Create trigger for messages auto-increment
        cursor.execute('''
            CREATE OR REPLACE TRIGGER messages_bir
            BEFORE INSERT ON messages
            FOR EACH ROW
            BEGIN
                IF :NEW.id IS NULL THEN
                    SELECT messages_seq.NEXTVAL INTO :NEW.id FROM DUAL;
                END IF;
            END;
        ''')
        print("✅ Created messages auto-increment trigger")
        
        # Create indexes
        cursor.execute('CREATE INDEX idx_users_email ON users(email)')
        cursor.execute('CREATE INDEX idx_users_online ON users(is_online)')
        cursor.execute('CREATE INDEX idx_messages_sender ON messages(sender_id)')
        cursor.execute('CREATE INDEX idx_messages_receiver ON messages(receiver_id)')
        cursor.execute('CREATE INDEX idx_messages_timestamp ON messages(timestamp DESC)')
        print("✅ Created indexes")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print()
        print("=" * 60)
        print("  ✨ Database Setup Complete!")
        print("=" * 60)
        print()
        print("📊 Tables created:")
        print("   - users")
        print("   - messages")
        print()
        print("🔢 Sequences created:")
        print("   - users_seq")
        print("   - messages_seq")
        print()
        print("🚀 You can now run: python app_oracle.py")
        print()
        
    except cx_Oracle.Error as error:
        print(f"❌ Error: {error}")
        print()
        print("💡 Troubleshooting:")
        print("   1. Make sure Oracle Database is running")
        print("   2. Check username and password in this file")
        print("   3. Verify DSN (host:port/service_name)")
        print("   4. Ensure user has necessary privileges")
        print()
        return False
    
    return True

def test_connection():
    """Test Oracle connection"""
    try:
        print("🔍 Testing Oracle connection...")
        conn = cx_Oracle.connect(**ORACLE_CONFIG)
        
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM v$version WHERE banner LIKE \'Oracle%\'')
        version = cursor.fetchone()
        
        if version:
            print(f"✅ Connected to: {version[0]}")
        
        cursor.close()
        conn.close()
        return True
        
    except cx_Oracle.Error as error:
        print(f"❌ Connection failed: {error}")
        print()
        print("💡 Common issues:")
        print("   1. Oracle Database not running")
        print("   2. Wrong username/password")
        print("   3. Wrong DSN (should be: host:port/service_name)")
        print("   4. Oracle client not installed (install cx_Oracle)")
        print()
        print("📚 Installation help:")
        print("   pip install cx_Oracle")
        print("   Download Oracle Instant Client from:")
        print("   https://www.oracle.com/database/technologies/instant-client/downloads.html")
        print()
        return False

def main():
    print()
    print("=" * 60)
    print("  ChatPoint - Oracle Database Initialization")
    print("=" * 60)
    print()
    
    # Show user creation instructions
    create_user_and_schema()
    
    input("Press Enter after creating the user (or Ctrl+C to exit)...")
    print()
    
    # Test connection
    if not test_connection():
        return
    
    print()
    
    # Create tables
    if not create_tables():
        return
    
    print("=" * 60)
    print()

if __name__ == '__main__':
    main()
