-- ChatPoint Database Schema for Oracle Database
-- Run this as SYSTEM user first to create the chatpoint user

-- ============================================
-- STEP 1: Create User (Run as SYSTEM/SYS)
-- ============================================

-- Connect as SYSTEM
-- sqlplus system/password@XE

-- Create user
CREATE USER chatpoint IDENTIFIED BY chatpoint123;

-- Grant privileges
GRANT CONNECT, RESOURCE TO chatpoint;
GRANT CREATE SESSION TO chatpoint;
GRANT CREATE TABLE TO chatpoint;
GRANT CREATE SEQUENCE TO chatpoint;
GRANT CREATE TRIGGER TO chatpoint;
GRANT UNLIMITED TABLESPACE TO chatpoint;

-- Exit and reconnect as chatpoint user
-- EXIT;
-- sqlplus chatpoint/chatpoint123@XE

-- ============================================
-- STEP 2: Create Tables (Run as chatpoint user)
-- ============================================

-- Drop existing objects (if any)
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE messages CASCADE CONSTRAINTS';
EXCEPTION
    WHEN OTHERS THEN NULL;
END;
/

BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE users CASCADE CONSTRAINTS';
EXCEPTION
    WHEN OTHERS THEN NULL;
END;
/

BEGIN
    EXECUTE IMMEDIATE 'DROP SEQUENCE users_seq';
EXCEPTION
    WHEN OTHERS THEN NULL;
END;
/

BEGIN
    EXECUTE IMMEDIATE 'DROP SEQUENCE messages_seq';
EXCEPTION
    WHEN OTHERS THEN NULL;
END;
/

-- Create sequences for auto-increment IDs
CREATE SEQUENCE users_seq
START WITH 1
INCREMENT BY 1
NOCACHE
NOCYCLE;

CREATE SEQUENCE messages_seq
START WITH 1
INCREMENT BY 1
NOCACHE
NOCYCLE;

-- Create users table
CREATE TABLE users (
    id NUMBER PRIMARY KEY,
    name VARCHAR2(100) NOT NULL,
    email VARCHAR2(100) UNIQUE NOT NULL,
    password VARCHAR2(255) NOT NULL,
    profile_image VARCHAR2(255) DEFAULT 'default.png',
    last_seen TIMESTAMP,
    is_online NUMBER(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create trigger for users auto-increment
CREATE OR REPLACE TRIGGER users_bir
BEFORE INSERT ON users
FOR EACH ROW
BEGIN
    IF :NEW.id IS NULL THEN
        SELECT users_seq.NEXTVAL INTO :NEW.id FROM DUAL;
    END IF;
END;
/

-- Create messages table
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
);

-- Create trigger for messages auto-increment
CREATE OR REPLACE TRIGGER messages_bir
BEFORE INSERT ON messages
FOR EACH ROW
BEGIN
    IF :NEW.id IS NULL THEN
        SELECT messages_seq.NEXTVAL INTO :NEW.id FROM DUAL;
    END IF;
END;
/

-- Create indexes for better performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_online ON users(is_online);
CREATE INDEX idx_messages_sender ON messages(sender_id);
CREATE INDEX idx_messages_receiver ON messages(receiver_id);
CREATE INDEX idx_messages_timestamp ON messages(timestamp DESC);
CREATE INDEX idx_conversation ON messages(sender_id, receiver_id, timestamp);

-- Verify tables were created
SELECT table_name FROM user_tables ORDER BY table_name;

-- View table structures
DESCRIBE users;
DESCRIBE messages;

-- Display success message
SELECT 'Database setup complete!' AS status FROM DUAL;

-- ============================================
-- USEFUL QUERIES
-- ============================================

-- View all users
-- SELECT * FROM users;

-- View all messages
-- SELECT * FROM messages;

-- View online users
-- SELECT name, email FROM users WHERE is_online = 1;

-- View messages with user names
-- SELECT 
--     m.id,
--     sender.name AS sender_name,
--     receiver.name AS receiver_name,
--     m.message_text,
--     m.timestamp
-- FROM messages m
-- JOIN users sender ON m.sender_id = sender.id
-- JOIN users receiver ON m.receiver_id = receiver.id
-- ORDER BY m.timestamp DESC;

-- Count users
-- SELECT COUNT(*) as total_users FROM users;

-- Count messages
-- SELECT COUNT(*) as total_messages FROM messages;
