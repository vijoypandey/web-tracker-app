#!/usr/bin/env python3
"""
Web Tracker Startup Script
Provides easy access to different components of the application
"""

import os
import sys
import subprocess
from dotenv import load_dotenv

def load_environment():
    """Load environment variables from .env file"""
    if os.path.exists('.env'):
        load_dotenv()
        print("✓ Environment variables loaded from .env")
    else:
        print("⚠ No .env file found. Please copy env.example to .env and configure it.")
        return False
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import flask
        import requests
        import schedule
        print("✓ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def start_web_app():
    """Start the web application"""
    print("Starting Web Tracker application...")
    print("Web interface will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop")
    
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\nWeb application stopped")

def start_scheduler():
    """Start the daily scheduler"""
    print("Starting daily tracking scheduler...")
    print("Scheduler will run daily at 9:00 AM")
    print("Press Ctrl+C to stop")
    
    try:
        subprocess.run([sys.executable, "scheduler.py"])
    except KeyboardInterrupt:
        print("\nScheduler stopped")

def run_manual_tracking():
    """Run manual tracking"""
    print("Running manual tracking for all active phrases...")
    
    try:
        subprocess.run([sys.executable, "scheduler.py", "manual"])
    except Exception as e:
        print(f"Error running manual tracking: {e}")

def test_email():
    """Test email configuration"""
    print("Testing email configuration...")
    
    try:
        subprocess.run([sys.executable, "scheduler.py", "test-email"])
    except Exception as e:
        print(f"Error testing email: {e}")

def show_menu():
    """Show the main menu"""
    print("\n" + "="*50)
    print("🌐 Web Tracker - News & Article Monitoring")
    print("="*50)
    print("1. Start Web Application")
    print("2. Start Daily Scheduler")
    print("3. Run Manual Tracking")
    print("4. Test Email Configuration")
    print("5. Install Dependencies")
    print("6. Exit")
    print("="*50)

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
    except Exception as e:
        print(f"✗ Error installing dependencies: {e}")

def main():
    """Main function"""
    if not check_dependencies():
        return
    
    if not load_environment():
        print("Please configure your environment variables first.")
        return
    
    while True:
        show_menu()
        choice = input("\nSelect an option (1-6): ").strip()
        
        if choice == "1":
            start_web_app()
        elif choice == "2":
            start_scheduler()
        elif choice == "3":
            run_manual_tracking()
        elif choice == "4":
            test_email()
        elif choice == "5":
            install_dependencies()
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main() 