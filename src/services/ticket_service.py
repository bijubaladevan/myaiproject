from datetime import datetime, timedelta
from typing import List, Optional
from src.database.db import TicketDatabase
from src.models.ticket import Ticket, TicketStatus, TicketPriority

class TicketService:
    """Service layer for ticket operations"""
    
    def __init__(self, db_path: str = "tickets.db"):
        self.db = TicketDatabase(db_path)
    
    def create_ticket(self, title: str, description: str, priority: str, 
                     created_by: str, location: str = None, 
                     category: str = None, tags: List[str] = None) -> int:
        """Create a new support ticket"""
        ticket_id = self.db.create_ticket(title, description, priority, created_by, 
                                         location, category, tags)
        self.db.add_history(ticket_id, "created", created_by, new_value=f"Ticket {ticket_id} created")
        return ticket_id
    
    def get_ticket(self, ticket_id: int) -> Optional[Ticket]:
        """Retrieve ticket by ID"""
        return self.db.get_ticket(ticket_id)
    
    def list_all_tickets(self) -> List[Ticket]:
        """List all tickets"""
        return self.db.get_all_tickets()
    
    def get_open_tickets(self) -> List[Ticket]:
        """Get all open tickets"""
        return self.db.get_open_tickets()
    
    def get_tickets_by_status(self, status: str) -> List[Ticket]:
        """Get tickets by status"""
        return self.db.get_all_tickets(status=status)
    
    def get_tickets_by_priority(self, priority: str) -> List[Ticket]:
        """Get tickets by priority level"""
        return self.db.get_tickets_by_priority(priority)
    
    def get_user_tickets(self, assigned_to: str) -> List[Ticket]:
        """Get tickets assigned to a specific user"""
        return self.db.get_all_tickets(assigned_to=assigned_to)
    
    def assign_ticket(self, ticket_id: int, assigned_to: str, assigned_by: str) -> bool:
        """Assign ticket to staff member"""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            return False
        
        old_assignment = ticket.assigned_to or "Unassigned"
        self.db.assign_ticket(ticket_id, assigned_to)
        self.db.add_history(ticket_id, "assigned", assigned_by, old_assignment, assigned_to)
        return True
    
    def update_status(self, ticket_id: int, new_status: str, updated_by: str) -> bool:
        """Update ticket status"""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            return False
        
        old_status = ticket.status.value
        self.db.update_ticket(ticket_id, status=new_status)
        self.db.add_history(ticket_id, "status_changed", updated_by, old_status, new_status)
        
        if new_status == TicketStatus.RESOLVED.value:
            self.db.update_ticket(ticket_id, resolved_at=datetime.now())
        
        return True
    
    def update_priority(self, ticket_id: int, new_priority: str, updated_by: str) -> bool:
        """Update ticket priority"""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            return False
        
        old_priority = ticket.priority.value
        self.db.update_ticket(ticket_id, priority=new_priority)
        self.db.add_history(ticket_id, "priority_changed", updated_by, old_priority, new_priority)
        return True
    
    def close_ticket(self, ticket_id: int, closed_by: str) -> bool:
        """Close a ticket"""
        ticket = self.get_ticket(ticket_id)
        if not ticket:
            return False
        
        self.db.close_ticket(ticket_id)
        self.db.add_history(ticket_id, "closed", closed_by, ticket.status.value, 
                           TicketStatus.CLOSED.value)
        return True
    
    def get_ticket_history(self, ticket_id: int) -> List[dict]:
        """Get full ticket history"""
        return self.db.get_ticket_history(ticket_id)
    
    def get_daily_stats(self) -> dict:
        """Get daily statistics"""
        all_tickets = self.db.get_all_tickets()
        today = datetime.now().date()
        
        today_tickets = [t for t in all_tickets if t.created_at.date() == today]
        
        return {
            "total_tickets": len(all_tickets),
            "today_created": len(today_tickets),
            "open": len([t for t in all_tickets if t.status == TicketStatus.OPEN]),
            "in_progress": len([t for t in all_tickets if t.status == TicketStatus.IN_PROGRESS]),
            "resolved": len([t for t in all_tickets if t.status == TicketStatus.RESOLVED]),
            "critical": len([t for t in all_tickets if t.priority == TicketPriority.CRITICAL]),
            "high": len([t for t in all_tickets if t.priority == TicketPriority.HIGH]),
        }
    
    def get_sla_breaches(self) -> List[Ticket]:
        """Get tickets that may have breached SLA (open for > 24 hours)"""
        open_tickets = self.get_open_tickets()
        now = datetime.now()
        
        breached = []
        for ticket in open_tickets:
            age = now - ticket.created_at
            if age > timedelta(hours=24):
                breached.append(ticket)
        
        return breached
    
    def search_tickets(self, keyword: str) -> List[Ticket]:
        """Search tickets by title or description"""
        all_tickets = self.db.get_all_tickets()
        keyword_lower = keyword.lower()
        
        return [t for t in all_tickets 
                if keyword_lower in t.title.lower() or 
                   keyword_lower in t.description.lower()]
