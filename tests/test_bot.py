import unittest
import os
import tempfile
from src.bot import TicketBot
from src.models.ticket import TicketStatus, TicketPriority

class TestTicketBot(unittest.TestCase):
    """Test cases for TicketBot"""
    
    def setUp(self):
        """Set up test database"""
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        self.bot = TicketBot(self.temp_db.name)
    
    def tearDown(self):
        """Clean up test database"""
        self.bot.service.db.close()
        os.unlink(self.temp_db.name)
    
    def test_create_ticket(self):
        """Test ticket creation"""
        result = self.bot.create_new_ticket(
            "Test Issue",
            "This is a test issue",
            "high",
            "test_user"
        )
        
        self.assertTrue(result["success"])
        self.assertEqual(result["ticket_id"], 1)
        self.assertIn("created successfully", result["message"])
    
    def test_view_ticket(self):
        """Test viewing ticket"""
        self.bot.create_new_ticket(
            "Test Issue",
            "This is a test issue",
            "medium",
            "test_user"
        )
        
        result = self.bot.view_ticket(1)
        self.assertTrue(result["success"])
        self.assertEqual(result["ticket"].title, "Test Issue")
    
    def test_list_tickets(self):
        """Test listing tickets"""
        self.bot.create_new_ticket("Issue 1", "Desc 1", "low", "user1")
        self.bot.create_new_ticket("Issue 2", "Desc 2", "high", "user2")
        
        result = self.bot.list_tickets()
        self.assertTrue(result["success"])
        self.assertEqual(result["count"], 2)
    
    def test_assign_ticket(self):
        """Test ticket assignment"""
        self.bot.create_new_ticket("Test Issue", "Desc", "medium", "user1")
        result = self.bot.assign_ticket(1, "user2", "user1")
        
        self.assertTrue(result["success"])
        ticket = self.bot.service.get_ticket(1)
        self.assertEqual(ticket.assigned_to, "user2")
    
    def test_update_status(self):
        """Test status update"""
        self.bot.create_new_ticket("Test Issue", "Desc", "low", "user1")
        result = self.bot.update_status(1, "in_progress", "user1")
        
        self.assertTrue(result["success"])
        ticket = self.bot.service.get_ticket(1)
        self.assertEqual(ticket.status.value, "in_progress")
    
    def test_get_stats(self):
        """Test statistics"""
        self.bot.create_new_ticket("Issue 1", "Desc 1", "critical", "user1")
        self.bot.create_new_ticket("Issue 2", "Desc 2", "high", "user2")
        
        result = self.bot.get_stats()
        self.assertTrue(result["success"])
        stats = result["stats"]
        self.assertEqual(stats["total_tickets"], 2)
        self.assertEqual(stats["critical"], 1)
        self.assertEqual(stats["high"], 1)
    
    def test_search_tickets(self):
        """Test ticket search"""
        self.bot.create_new_ticket("Security Breach", "Desc 1", "critical", "user1")
        self.bot.create_new_ticket("Normal Issue", "Desc 2", "low", "user2")
        
        result = self.bot.search_tickets("Security")
        self.assertTrue(result["success"])
        self.assertEqual(result["count"], 1)
        self.assertEqual(result["tickets"][0].title, "Security Breach")

if __name__ == '__main__':
    unittest.main()
