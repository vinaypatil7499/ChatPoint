#!/usr/bin/env python3
"""
ChatPoint - Automated Database Installation Script
This script will create all three databases: SQLite, MySQL, and Oracle
"""

import subprocess
import sys
import os

def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60 + "\n")

def print_success(text):
    """Print success message"""
    print(f"✅ {text}")

def print_error(text):
    """Print error message"""
    print(f"❌ {text}")

def print_info(text):
    """Print info message"""
    print(f"ℹ️  {text}")

def run_command(command, description):
    """Run a command and return success status"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            capture_output=True,
            text=True
        )
        print_success(f"{description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"{description} failed")
        if e.stderr:
            print(f"   Error: {e.stderr}")
        return False

def check_python():
    """Check Python version"""
    print_header("Checking Python Version")
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error("Python 3.8 or higher is required!")
        return False
    
    print_success("Python version is compatible")
    return True

def install_dependencies():
    """Install all Python dependencies"""
    print_header("Installing Python Dependencies")
    
    # Check if requirements_all.txt exists
    if not os.path.exists('requirements_all.txt'):
        print_error("requirements_all.txt not found!")
        return False
    
    # Install dependencies
    return run_command(
        f"{sys.executable} -m pip install -r requirements_all.txt",
        "Installing dependencies"
    )

def create_sqlite_db():
    """Create SQLite database"""
    print_header("Creating SQLite Database")
    
    if not os.path.exists('init_db.py'):
        print_error("init_db.py not found!")
        return False
    
    return run_command(
        f"{sys.executable} init_db.py",
        "Creating SQLite database"
    )

def create_mysql_db():
    """Create MySQL database"""
    print_header("Creating MySQL Database")
    
    if not os.path.exists('init_db_mysql.py'):
        print_error("init_db_mysql.py not found!")
        return False
    
    print_info("Make sure MySQL is running and credentials are configured!")
    print_info("Edit init_db_mysql.py and app_mysql.py with your MySQL password")
    
    response = input("\nHave you configured MySQL credentials? (y/n): ").lower()
    if response != 'y':
        print_info("Skipping MySQL database creation")
        print_info("Configure credentials and run: python init_db_mysql.py")
        return None
    
    return run_command(
        f"{sys.executable} init_db_mysql.py",
        "Creating MySQL database"
    )

def create_oracle_db():
    """Create Oracle database"""
    print_header("Creating Oracle Database")
    
    if not os.path.exists('init_db_oracle.py'):
        print_error("init_db_oracle.py not found!")
        return False
    
    print_info("Make sure Oracle Database is running and user is created!")
    print_info("Edit init_db_oracle.py and app_oracle.py with your Oracle credentials")
    
    response = input("\nHave you configured Oracle credentials and created user? (y/n): ").lower()
    if response != 'y':
        print_info("Skipping Oracle database creation")
        print_info("Configure credentials and run: python init_db_oracle.py")
        return None
    
    return run_command(
        f"{sys.executable} init_db_oracle.py",
        "Creating Oracle database"
    )

def print_summary(results):
    """Print installation summary"""
    print_header("Installation Summary")
    
    print("Database Status:")
    print(f"  SQLite:  {'✅ Created' if results['sqlite'] else '❌ Failed' if results['sqlite'] is False else '⏭️  Skipped'}")
    print(f"  MySQL:   {'✅ Created' if results['mysql'] else '❌ Failed' if results['mysql'] is False else '⏭️  Skipped'}")
    print(f"  Oracle:  {'✅ Created' if results['oracle'] else '❌ Failed' if results['oracle'] is False else '⏭️  Skipped'}")
    
    print("\n" + "=" * 60)
    print("\n🎉 Installation Complete!\n")
    
    print("Run your application:")
    if results['sqlite']:
        print("  python app.py          # SQLite version")
    if results['mysql']:
        print("  python app_mysql.py    # MySQL version")
    if results['oracle']:
        print("  python app_oracle.py   # Oracle version")
    
    print("\nAccess at: http://localhost:5000")
    print()

def main():
    """Main installation function"""
    print_header("ChatPoint - Automated Database Installation")
    print("This script will install all dependencies and create databases")
    print()
    
    # Check Python version
    if not check_python():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print_error("Failed to install dependencies!")
        sys.exit(1)
    
    # Track results
    results = {
        'sqlite': False,
        'mysql': False,
        'oracle': False
    }
    
    # Create databases
    results['sqlite'] = create_sqlite_db()
    results['mysql'] = create_mysql_db()
    results['oracle'] = create_oracle_db()
    
    # Print summary
    print_summary(results)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Installation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Unexpected error: {e}")
        sys.exit(1)
