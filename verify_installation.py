#!/usr/bin/env python3
"""
Installation & Quick Test Script
Run this to verify everything is working
"""

import os
import sys
import subprocess

def check_python():
    """Check Python version"""
    print("✓ Python version:", sys.version.split()[0])
    return sys.version_info >= (3, 7)

def check_dependencies():
    """Check if dependencies can be imported"""
    print("\n📦 Checking dependencies...")
    deps = ['flask', 'discord', 'dotenv', 'pydantic']
    
    for dep in deps:
        try:
            __import__(dep)
            print(f"  ✓ {dep}")
        except ImportError:
            print(f"  ✗ {dep} - NOT INSTALLED")
            return False
    return True

def check_database():
    """Check if database is accessible"""
    print("\n🗄️  Checking database...")
    try:
        from src.bot import TicketBot
        bot = TicketBot()
        print("  ✓ Database accessible")
        print(f"  ✓ Database path: tickets.db")
        return True
    except Exception as e:
        print(f"  ✗ Database error: {e}")
        return False

def test_ticket_creation():
    """Test creating a ticket"""
    print("\n🧪 Testing ticket creation...")
    try:
        from src.bot import TicketBot
        bot = TicketBot()
        
        result = bot.create_new_ticket(
            title="Test Ticket",
            description="This is a test",
            priority="medium",
            created_by="test_user"
        )
        
        if result['success']:
            print(f"  ✓ Created test ticket #{result['ticket_id']}")
            return True
        else:
            print(f"  ✗ Failed: {result['message']}")
            return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def test_ticket_listing():
    """Test listing tickets"""
    print("\n📋 Testing ticket listing...")
    try:
        from src.bot import TicketBot
        bot = TicketBot()
        
        result = bot.list_tickets()
        if result['success']:
            count = result['count']
            print(f"  ✓ Listed {count} tickets")
            return True
        else:
            print(f"  ✗ Failed: {result['message']}")
            return False
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 60)
    print("🔒 Security Ticket Bot - Installation Check")
    print("=" * 60)
    
    # Check Python
    print("\n✓ Python Check")
    if not check_python():
        print("✗ Python 3.7+ required")
        return False
    
    # Check dependencies
    if not check_dependencies():
        print("\n⚠️  Missing dependencies!")
        print("Run: pip install -r requirements.txt")
        return False
    
    # Check database
    if not check_database():
        print("⚠️  Database issue")
        return False
    
    # Test functionality
    if not test_ticket_creation():
        print("⚠️  Ticket creation failed")
        return False
    
    if not test_ticket_listing():
        print("⚠️  Ticket listing failed")
        return False
    
    # Success!
    print("\n" + "=" * 60)
    print("✅ All checks passed! System is ready.")
    print("=" * 60)
    print("\n🚀 Next steps:")
    print("  1. Run: python app.py           (Web Dashboard)")
    print("  2. Run: python discord_bot.py   (Discord Bot)")
    print("  3. Run: python main.py          (CLI Interface)")
    print("  4. Or: run.bat                  (Windows Launcher)")
    print("  5. Or: ./run.sh                 (Linux/macOS Launcher)")
    print("\n📚 Documentation:")
    print("  - QUICK_REFERENCE.md            (Start here!)")
    print("  - SETUP_GUIDE.md                (Detailed setup)")
    print("  - DOCUMENTATION.md              (Complete docs)")
    print("=" * 60)
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
