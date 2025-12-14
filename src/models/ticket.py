from datetime import datetime
from enum import Enum
from typing import Optional
from dataclasses import dataclass

class TicketStatus(Enum):
    """Ticket status enumeration"""
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"
    PENDING = "pending"

class TicketPriority(Enum):
    """Ticket priority levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class Ticket:
    """Ticket model for security system"""
    id: int
    title: str
    description: str
    priority: TicketPriority
    status: TicketStatus
    assigned_to: Optional[str]
    created_by: str
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime] = None
    location: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[list] = None

    def __post_init__(self):
        if isinstance(self.priority, str):
            self.priority = TicketPriority(self.priority)
        if isinstance(self.status, str):
            self.status = TicketStatus(self.status)
        if self.tags is None:
            self.tags = []

@dataclass
class TicketUpdate:
    """Model for ticket updates"""
    ticket_id: int
    status: Optional[TicketStatus] = None
    priority: Optional[TicketPriority] = None
    assigned_to: Optional[str] = None
    notes: Optional[str] = None
    updated_at: datetime = None

    def __post_init__(self):
        if self.updated_at is None:
            self.updated_at = datetime.now()
