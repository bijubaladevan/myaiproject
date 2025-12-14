import sqlite3
from pathlib import Path
from datetime import datetime
from typing import List, Optional
from src.models.ticket import Ticket, TicketStatus, TicketPriority

class TicketDatabase:
    """SQLite database handler for ticket management"""
    
    def __init__(self, db_path: str = "tickets.db"):
        self.db_path = db_path
        self.conn = None
        self.init_db()
    
    def connect(self):
        """Connect to database"""
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_path)
            self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            self.conn = None
    
    def init_db(self):
        """Initialize database tables"""
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL,
                assigned_to TEXT,
                created_by TEXT NOT NULL,
                created_at TIMESTAMP NOT NULL,
                updated_at TIMESTAMP NOT NULL,
                resolved_at TIMESTAMP,
                location TEXT,
                category TEXT,
                tags TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ticket_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id INTEGER NOT NULL,
                action TEXT NOT NULL,
                changed_by TEXT NOT NULL,
                old_value TEXT,
                new_value TEXT,
                timestamp TIMESTAMP NOT NULL,
                FOREIGN KEY (ticket_id) REFERENCES tickets(id)
            )
        ''')
        
        conn.commit()
    
    def create_ticket(self, title: str, description: str, priority: str, 
                     created_by: str, location: str = None, 
                     category: str = None, tags: List[str] = None) -> int:
        """Create a new ticket"""
        conn = self.connect()
        cursor = conn.cursor()
        now = datetime.now()
        tags_str = ",".join(tags) if tags else ""
        
        cursor.execute('''
            INSERT INTO tickets 
            (title, description, priority, status, created_by, created_at, updated_at, location, category, tags)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (title, description, priority, TicketStatus.OPEN.value, created_by, now, now, location, category, tags_str))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_ticket(self, ticket_id: int) -> Optional[Ticket]:
        """Get ticket by ID"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tickets WHERE id = ?', (ticket_id,))
        row = cursor.fetchone()
        
        if row:
            return self._row_to_ticket(row)
        return None
    
    def get_all_tickets(self, status: str = None, assigned_to: str = None) -> List[Ticket]:
        """Get all tickets with optional filters"""
        conn = self.connect()
        cursor = conn.cursor()
        
        query = 'SELECT * FROM tickets WHERE 1=1'
        params = []
        
        if status:
            query += ' AND status = ?'
            params.append(status)
        
        if assigned_to:
            query += ' AND assigned_to = ?'
            params.append(assigned_to)
        
        query += ' ORDER BY created_at DESC'
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        return [self._row_to_ticket(row) for row in rows]
    
    def update_ticket(self, ticket_id: int, **kwargs) -> bool:
        """Update ticket fields"""
        conn = self.connect()
        cursor = conn.cursor()
        
        allowed_fields = ['status', 'priority', 'assigned_to', 'description', 'resolved_at']
        updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
        
        if not updates:
            return False
        
        updates['updated_at'] = datetime.now()
        
        set_clause = ', '.join([f'{k} = ?' for k in updates.keys()])
        query = f'UPDATE tickets SET {set_clause} WHERE id = ?'
        
        cursor.execute(query, list(updates.values()) + [ticket_id])
        conn.commit()
        
        return cursor.rowcount > 0
    
    def assign_ticket(self, ticket_id: int, assigned_to: str) -> bool:
        """Assign ticket to a staff member"""
        return self.update_ticket(ticket_id, assigned_to=assigned_to)
    
    def resolve_ticket(self, ticket_id: int) -> bool:
        """Mark ticket as resolved"""
        return self.update_ticket(ticket_id, status=TicketStatus.RESOLVED.value, 
                                resolved_at=datetime.now())
    
    def close_ticket(self, ticket_id: int) -> bool:
        """Close a ticket"""
        return self.update_ticket(ticket_id, status=TicketStatus.CLOSED.value)
    
    def get_open_tickets(self) -> List[Ticket]:
        """Get all open tickets"""
        return self.get_all_tickets(status=TicketStatus.OPEN.value)
    
    def get_tickets_by_priority(self, priority: str) -> List[Ticket]:
        """Get tickets by priority"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tickets WHERE priority = ? ORDER BY created_at DESC', (priority,))
        rows = cursor.fetchall()
        return [self._row_to_ticket(row) for row in rows]
    
    def add_history(self, ticket_id: int, action: str, changed_by: str, 
                   old_value: str = None, new_value: str = None):
        """Add ticket history entry"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO ticket_history 
            (ticket_id, action, changed_by, old_value, new_value, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (ticket_id, action, changed_by, old_value, new_value, datetime.now()))
        conn.commit()
    
    def get_ticket_history(self, ticket_id: int) -> List[dict]:
        """Get ticket history"""
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM ticket_history WHERE ticket_id = ? ORDER BY timestamp DESC', 
                      (ticket_id,))
        return [dict(row) for row in cursor.fetchall()]
    
    def _row_to_ticket(self, row) -> Ticket:
        """Convert database row to Ticket object"""
        tags = row['tags'].split(',') if row['tags'] else []
        return Ticket(
            id=row['id'],
            title=row['title'],
            description=row['description'],
            priority=TicketPriority(row['priority']),
            status=TicketStatus(row['status']),
            assigned_to=row['assigned_to'],
            created_by=row['created_by'],
            created_at=datetime.fromisoformat(row['created_at']),
            updated_at=datetime.fromisoformat(row['updated_at']),
            resolved_at=datetime.fromisoformat(row['resolved_at']) if row['resolved_at'] else None,
            location=row['location'],
            category=row['category'],
            tags=tags
        )
