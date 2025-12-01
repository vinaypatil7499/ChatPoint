-- ChatPoint Database Schema for MySQL
-- You can import this file directly in MySQL Workbench

-- Create database
CREATE DATABASE IF NOT EXISTS chatpoint
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Use the database
USE chatpoint;

-- Drop tables if they exist (for clean setup)
DROP TABLE IF EXISTS messages;
DROP TABLE IF EXISTS users;

-- Create users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL COMMENT 'Hashed password using Werkzeug',
    profile_image VARCHAR(255) DEFAULT 'default.png',
    last_seen TIMESTAMP NULL DEFAULT NULL,
    is_online BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    -- Indexes for better performance
    INDEX idx_email (email),
    INDEX idx_is_online (is_online),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB 
DEFAULT CHARSET=utf8mb4 
COLLATE=utf8mb4_unicode_ci
COMMENT='Stores user account information';

-- Create messages table
CREATE TABLE messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sender_id INT NOT NULL,
    receiver_id INT NOT NULL,
    message_text TEXT COMMENT 'Encrypted or plain text message',
    file_url VARCHAR(500) COMMENT 'Path to uploaded file',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN DEFAULT FALSE,
    
    -- Foreign keys
    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE,
    
    -- Indexes for better query performance
    INDEX idx_sender (sender_id),
    INDEX idx_receiver (receiver_id),
    INDEX idx_timestamp (timestamp DESC),
    INDEX idx_conversation (sender_id, receiver_id, timestamp),
    INDEX idx_is_read (is_read)
) ENGINE=InnoDB 
DEFAULT CHARSET=utf8mb4 
COLLATE=utf8mb4_unicode_ci
COMMENT='Stores chat messages between users';

-- Insert sample users (optional - for testing)
-- Password is 'password123' hashed with Werkzeug
INSERT INTO users (name, email, password, is_online) VALUES
('Alice Johnson', 'alice@test.com', 'scrypt:32768:8:1$xYzAbC123$abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890', FALSE),
('Bob Smith', 'bob@test.com', 'scrypt:32768:8:1$xYzAbC123$abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890', FALSE),
('Charlie Brown', 'charlie@test.com', 'scrypt:32768:8:1$xYzAbC123$abcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890', FALSE);

-- Note: The password hashes above are examples. 
-- Real hashes will be generated when users register through the app.

-- Verify tables were created
SHOW TABLES;

-- View table structures
DESCRIBE users;
DESCRIBE messages;

-- Display success message
SELECT 'Database setup complete!' AS Status;
