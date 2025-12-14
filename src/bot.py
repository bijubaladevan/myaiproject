import os
from datetime import datetime
from dotenv import load_dotenv
from src.services.ticket_service import TicketService
from src.models.ticket import TicketStatus, TicketPriority

load_dotenv()

class TicketBot:
    """Main bot class for managing security tickets"""
    
    def __init__(self, db_path: str = "tickets.db"):
        self.service = TicketService(db_path)
        self.db_path = db_path
    
    def create_new_ticket(self, title: str, description: str, priority: str,
                         created_by: str, location: str = None,
                         category: str = None, tags: list = None) -> dict:
        """Create a new ticket and return ticket info"""
        try:
            ticket_id = self.service.create_ticket(title, description, priority,
                                                   created_by, location, category, tags)
            ticket = self.service.get_ticket(ticket_id)
            return {
                "success": True,
                "ticket_id": ticket_id,
                "message": f"Ticket #{ticket_id} created successfully",
                "ticket": ticket
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error creating ticket: {str(e)}"
            }
    
    def list_tickets(self, status: str = None, assigned_to: str = None) -> dict:
        """List tickets with optional filters"""
        try:
            if status:
                tickets = self.service.get_tickets_by_status(status)
            elif assigned_to:
                tickets = self.service.get_user_tickets(assigned_to)
            else:
                tickets = self.service.list_all_tickets()
            
            return {
                "success": True,
                "count": len(tickets),
                "tickets": tickets
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error listing tickets: {str(e)}"
            }
    
    def view_ticket(self, ticket_id: int) -> dict:
        """View ticket details"""
        ticket = self.service.get_ticket(ticket_id)
        if not ticket:
            return {
                "success": False,
                "message": f"Ticket #{ticket_id} not found"
            }
        
        history = self.service.get_ticket_history(ticket_id)
        return {
            "success": True,
            "ticket": ticket,
            "history": history
        }
    
    def assign_ticket(self, ticket_id: int, assigned_to: str, assigned_by: str) -> dict:
        """Assign ticket to staff member"""
        success = self.service.assign_ticket(ticket_id, assigned_to, assigned_by)
        if success:
            return {
                "success": True,
                "message": f"Ticket #{ticket_id} assigned to {assigned_to}"
            }
        return {
            "success": False,
            "message": f"Failed to assign ticket #{ticket_id}"
        }
    
    def update_status(self, ticket_id: int, new_status: str, updated_by: str) -> dict:
        """Update ticket status"""
        try:
            valid_statuses = [s.value for s in TicketStatus]
            if new_status not in valid_statuses:
                return {
                    "success": False,
                    "message": f"Invalid status. Valid options: {valid_statuses}"
                }
            
            success = self.service.update_status(ticket_id, new_status, updated_by)
            if success:
                return {
                    "success": True,
                    "message": f"Ticket #{ticket_id} status updated to {new_status}"
                }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error updating status: {str(e)}"
            }
    
    def get_stats(self) -> dict:
        """Get daily statistics"""
        try:
            stats = self.service.get_daily_stats()
            return {
                "success": True,
                "stats": stats
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error getting stats: {str(e)}"
            }
    
    def get_sla_breaches(self) -> dict:
        """Get SLA breach alerts"""
        try:
            breached = self.service.get_sla_breaches()
            return {
                "success": True,
                "count": len(breached),
                "tickets": breached
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error getting SLA breaches: {str(e)}"
            }
    
    def search_tickets(self, keyword: str) -> dict:
        """Search tickets"""
        try:
            tickets = self.service.search_tickets(keyword)
            return {
                "success": True,
                "count": len(tickets),
                "tickets": tickets
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error searching tickets: {str(e)}"
            }
    
    def generate_report(self) -> dict:
        """Generate ticket report"""
        try:
            stats = self.service.get_daily_stats()
            open_tickets = self.service.get_open_tickets()
            sla_breaches = self.service.get_sla_breaches()
            
            report = {
                "generated_at": datetime.now().isoformat(),
                "summary": stats,
                "sla_breaches": len(sla_breaches),
                "top_priorities": {
                    "critical": stats.get("critical", 0),
                    "high": stats.get("high", 0)
                }
            }
            
            return {
                "success": True,
                "report": report
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Error generating report: {str(e)}"
            }
