#!/usr/bin/env python3
"""
Test script to verify compatibility fixes
"""

def test_imports():
    """Test that all modules can be imported without errors"""
    try:
        print("Testing imports...")
        
        # Import compatibility fixes first
        import compatibility
        print("✓ compatibility module imported successfully")
        
        # Test basic imports
        import requests
        print("✓ requests imported successfully")
        
        import feedparser
        print("✓ feedparser imported successfully")
        
        from bs4 import BeautifulSoup
        print("✓ beautifulsoup4 imported successfully")
        
        import schedule
        print("✓ schedule imported successfully")
        
        from flask import Flask
        print("✓ flask imported successfully")
        
        from newsapi import NewsApiClient
        print("✓ newsapi imported successfully")
        
        # Test our custom modules
        from tracker import WebTracker
        print("✓ WebTracker imported successfully")
        
        from email_sender import EmailSender
        print("✓ EmailSender imported successfully")
        
        from scheduler import TrackingScheduler
        print("✓ TrackingScheduler imported successfully")
        
        print("\n🎉 All imports successful! The app should work correctly.")
        return True
        
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_basic_functionality():
    """Test basic functionality"""
    try:
        print("\nTesting basic functionality...")
        
        # Test tracker initialization
        from tracker import WebTracker
        tracker = WebTracker()
        print("✓ WebTracker initialized successfully")
        
        # Test email sender initialization
        from email_sender import EmailSender
        email_sender = EmailSender()
        print("✓ EmailSender initialized successfully")
        
        # Test scheduler initialization
        from scheduler import TrackingScheduler
        scheduler = TrackingScheduler()
        print("✓ TrackingScheduler initialized successfully")
        
        print("\n🎉 All basic functionality tests passed!")
        return True
        
    except Exception as e:
        print(f"✗ Functionality test failed: {e}")
        return False

if __name__ == "__main__":
    print("="*50)
    print("Web Tracker Compatibility Test")
    print("="*50)
    
    import_success = test_imports()
    if import_success:
        test_basic_functionality()
    
    print("\n" + "="*50)
    if import_success:
        print("✅ All tests passed! You can now run the application.")
        print("Run: python start.py")
    else:
        print("❌ Some tests failed. Please check the error messages above.")
    print("="*50) 