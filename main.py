#!/usr/bin/env python3
"""
Security Ticket Bot - Main entry point
Daily ticket management system for physical security
"""

import sys
from src.bot import TicketBot

def print_menu():
    """Print main menu"""
    print("\n" + "="*60)
    print("SECURITY TICKET MANAGEMENT BOT")
    print("="*60)
    print("1. Create New Ticket")
    print("2. List All Tickets")
    print("3. View Ticket Details")
    print("4. Assign Ticket")
    print("5. Update Ticket Status")
    print("6. View Daily Statistics")
    print("7. Check SLA Breaches")
    print("8. Search Tickets")
    print("9. Generate Report")
    print("0. Exit")
    print("="*60)

def create_ticket_interactive(bot):
    """Interactive ticket creation"""
    print("\n--- CREATE NEW TICKET ---")
    title = input("Ticket Title: ").strip()
    if not title:
        print("Title is required")
        return
    
    description = input("Description: ").strip()
    if not description:
        print("Description is required")
        return
    
    print("Priority: LOW, MEDIUM, HIGH, CRITICAL")
    priority = input("Priority: ").lower().strip()
    if priority not in ["low", "medium", "high", "critical"]:
        print("Invalid priority")
        return
    
    created_by = input("Created By (Your Name): ").strip()
    if not created_by:
        print("Creator name is required")
        return
    
    location = input("Location (optional): ").strip() or None
    category = input("Category (optional): ").strip() or None
    tags_input = input("Tags (comma-separated, optional): ").strip()
    tags = [t.strip() for t in tags_input.split(",")] if tags_input else None
    
    result = bot.create_new_ticket(title, description, priority, created_by, 
                                   location, category, tags)
    
    if result["success"]:
        print(f"\n✓ {result['message']}")
        ticket = result['ticket']
        print(f"  Ticket ID: {ticket.id}")
        print(f"  Status: {ticket.status.value}")
        print(f"  Priority: {ticket.priority.value}")
    else:
        print(f"\n✗ {result['message']}")

def list_tickets_interactive(bot):
    """Interactive ticket listing"""
    print("\n--- LIST TICKETS ---")
    print("1. All Tickets")
    print("2. By Status")
    print("3. Assigned To Me")
    choice = input("Select: ").strip()
    
    if choice == "2":
        print("Status: OPEN, IN_PROGRESS, RESOLVED, CLOSED, PENDING")
        status = input("Enter status: ").lower().strip()
        result = bot.list_tickets(status=status)
    elif choice == "3":
        assigned_to = input("Your Name: ").strip()
        result = bot.list_tickets(assigned_to=assigned_to)
    else:
        result = bot.list_tickets()
    
    if result["success"]:
        print(f"\nFound {result['count']} ticket(s)")
        for ticket in result['tickets']:
            print(f"  #{ticket.id}: {ticket.title} [{ticket.priority.value.upper()}] - {ticket.status.value}")
    else:
        print(f"\n✗ {result['message']}")

def view_ticket_interactive(bot):
    """Interactive ticket viewing"""
    ticket_id = input("\nEnter Ticket ID: ").strip()
    try:
        ticket_id = int(ticket_id)
        result = bot.view_ticket(ticket_id)
        
        if result["success"]:
            ticket = result['ticket']
            print(f"\n--- TICKET #{ticket.id} ---")
            print(f"Title: {ticket.title}")
            print(f"Description: {ticket.description}")
            print(f"Priority: {ticket.priority.value.upper()}")
            print(f"Status: {ticket.status.value.upper()}")
            print(f"Created By: {ticket.created_by}")
            print(f"Assigned To: {ticket.assigned_to or 'Unassigned'}")
            print(f"Location: {ticket.location or 'N/A'}")
            print(f"Category: {ticket.category or 'N/A'}")
            print(f"Created At: {ticket.created_at}")
            print(f"Updated At: {ticket.updated_at}")
            
            if result['history']:
                print("\nHistory:")
                for entry in result['history'][:5]:
                    print(f"  - {entry['action']} by {entry['changed_by']} at {entry['timestamp']}")
        else:
            print(f"\n✗ {result['message']}")
    except ValueError:
        print("Invalid ticket ID")

def assign_ticket_interactive(bot):
    """Interactive ticket assignment"""
    ticket_id = input("\nEnter Ticket ID: ").strip()
    assigned_to = input("Assign To (Name): ").strip()
    assigned_by = input("Your Name: ").strip()
    
    try:
        ticket_id = int(ticket_id)
        result = bot.assign_ticket(ticket_id, assigned_to, assigned_by)
        print(f"\n✓ {result['message']}" if result["success"] else f"\n✗ {result['message']}")
    except ValueError:
        print("Invalid ticket ID")

def update_status_interactive(bot):
    """Interactive status update"""
    ticket_id = input("\nEnter Ticket ID: ").strip()
    print("Status: OPEN, IN_PROGRESS, RESOLVED, CLOSED, PENDING")
    new_status = input("New Status: ").lower().strip()
    updated_by = input("Your Name: ").strip()
    
    try:
        ticket_id = int(ticket_id)
        result = bot.update_status(ticket_id, new_status, updated_by)
        print(f"\n✓ {result['message']}" if result["success"] else f"\n✗ {result['message']}")
    except ValueError:
        print("Invalid ticket ID")

def view_stats(bot):
    """View daily statistics"""
    result = bot.get_stats()
    if result["success"]:
        stats = result['stats']
        print("\n--- DAILY STATISTICS ---")
        print(f"Total Tickets: {stats['total_tickets']}")
        print(f"Created Today: {stats['today_created']}")
        print(f"Open: {stats['open']}")
        print(f"In Progress: {stats['in_progress']}")
        print(f"Resolved: {stats['resolved']}")
        print(f"Critical: {stats['critical']}")
        print(f"High Priority: {stats['high']}")
    else:
        print(f"\n✗ {result['message']}")

def check_sla_breaches(bot):
    """Check for SLA breaches"""
    result = bot.get_sla_breaches()
    if result["success"]:
        print(f"\n--- SLA BREACHES ({result['count']}) ---")
        if result['count'] > 0:
            for ticket in result['tickets']:
                print(f"  #{ticket.id}: {ticket.title} - Open for {ticket.created_at}")
        else:
            print("No SLA breaches detected!")
    else:
        print(f"\n✗ {result['message']}")

def search_tickets_interactive(bot):
    """Search tickets"""
    keyword = input("\nSearch keyword: ").strip()
    result = bot.search_tickets(keyword)
    
    if result["success"]:
        print(f"\nFound {result['count']} ticket(s)")
        for ticket in result['tickets']:
            print(f"  #{ticket.id}: {ticket.title} - {ticket.status.value}")
    else:
        print(f"\n✗ {result['message']}")

def generate_report(bot):
    """Generate ticket report"""
    result = bot.generate_report()
    if result["success"]:
        report = result['report']
        print("\n--- TICKET REPORT ---")
        print(f"Generated: {report['generated_at']}")
        print("\nSummary:")
        stats = report['summary']
        print(f"  Total: {stats['total_tickets']}")
        print(f"  Open: {stats['open']}")
        print(f"  In Progress: {stats['in_progress']}")
        print(f"  Resolved: {stats['resolved']}")
        print(f"\nPriorities:")
        print(f"  Critical: {report['top_priorities']['critical']}")
        print(f"  High: {report['top_priorities']['high']}")
        print(f"  SLA Breaches: {report['sla_breaches']}")
    else:
        print(f"\n✗ {result['message']}")

def main():
    """Main function"""
    print("\n🔒 Initializing Security Ticket Bot...")
    bot = TicketBot()
    
    while True:
        print_menu()
        choice = input("Select option: ").strip()
        
        if choice == "1":
            create_ticket_interactive(bot)
        elif choice == "2":
            list_tickets_interactive(bot)
        elif choice == "3":
            view_ticket_interactive(bot)
        elif choice == "4":
            assign_ticket_interactive(bot)
        elif choice == "5":
            update_status_interactive(bot)
        elif choice == "6":
            view_stats(bot)
        elif choice == "7":
            check_sla_breaches(bot)
        elif choice == "8":
            search_tickets_interactive(bot)
        elif choice == "9":
            generate_report(bot)
        elif choice == "0":
            print("\n👋 Goodbye!")
            sys.exit(0)
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
