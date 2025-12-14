# 🔒 Security Ticket Bot - Complete Documentation

## Overview

The **Security Ticket Bot** is a comprehensive ticket management system designed for physical security operations. It provides three interfaces to manage daily security tickets:

1. **🌐 Web Dashboard** - Beautiful, responsive web interface
2. **🤖 Discord Bot** - Direct Discord integration for team collaboration
3. **💻 CLI Interface** - Command-line tool for power users

All three interfaces share the same SQLite database, so changes made in one are immediately visible in all others.

---

## 📦 Project Structure

```
security_ticket_bot/
├── src/
│   ├── models/
│   │   └── ticket.py              # Data models
│   ├── database/
│   │   └── db.py                  # SQLite handler
│   ├── services/
│   │   └── ticket_service.py      # Business logic
│   ├── bot.py                     # Main bot class
│   └── __init__.py
├── templates/                      # HTML templates for web
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── tickets_list.html
│   ├── ticket_detail.html
│   ├── create_ticket.html
│   ├── search.html
│   ├── reports.html
│   └── settings.html
├── tests/
│   └── test_bot.py                # Unit tests
├── app.py                         # Flask web app
├── discord_bot.py                 # Discord bot
├── main.py                        # CLI interface
├── run.bat                        # Windows starter
├── run.sh                         # Linux/macOS starter
├── requirements.txt               # Dependencies
├── .env.example                   # Environment template
├── README.md                      # Quick readme
├── SETUP_GUIDE.md                # Detailed setup
└── tickets.db                     # SQLite database (auto-created)
```

---

## 🚀 Quick Start

### Option 1: Windows Batch Script
```bash
cd C:\Users\ADMIN\AI-2\security_ticket_bot
run.bat
# Select option and press Enter
```

### Option 2: Linux/macOS Shell Script
```bash
cd ~/security_ticket_bot
chmod +x run.sh
./run.sh
```

### Option 3: Manual Setup
```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/macOS

# Install dependencies
pip install -r requirements.txt

# Run desired interface
python app.py          # Web dashboard
python discord_bot.py  # Discord bot
python main.py         # CLI
```

---

## 🌐 Web Dashboard

### Launch
```bash
python app.py
# Access: http://localhost:5000
```

### Demo Credentials
| Username | Password |
|----------|----------|
| admin | admin123 |
| security | security123 |
| supervisor | supervisor123 |

### Features

#### Dashboard
- Real-time statistics
- Ticket status breakdown
- Priority distribution
- SLA breach alerts
- Quick action buttons

#### Tickets
- List all tickets
- Filter by status
- View ticket details
- Inline editing
- Search functionality

#### Create Ticket
- Form-based creation
- Priority selection
- Location tagging
- Category assignment
- Custom tags

#### Ticket Details
- Full ticket information
- Complete history/audit trail
- Status updates via dropdown
- Priority adjustments
- Assignment management
- Interactive buttons

#### Search
- Keyword search
- Result highlighting
- Quick navigation

#### Reports
- Daily statistics
- Open tickets summary
- SLA breach list
- Priority overview
- Generated timestamp

#### Settings
- User profile
- Notification preferences
- System information

### Web Routes
```
GET  /                    - Home (redirect to dashboard)
GET  /login              - Login page
POST /login              - Process login
GET  /logout             - Logout
GET  /dashboard          - Main dashboard
GET  /tickets            - Ticket list
GET  /ticket/<id>        - Ticket details
GET  /ticket/new         - Create ticket form
POST /ticket/new         - Create ticket
GET  /search             - Search interface
GET  /reports            - Reports page
GET  /settings           - Settings page
POST /api/ticket/<id>/assign    - API: Assign
POST /api/ticket/<id>/status    - API: Update status
POST /api/ticket/<id>/priority  - API: Update priority
GET  /api/stats          - API: Statistics
GET  /api/sla-breaches   - API: SLA breaches
```

---

## 🤖 Discord Bot

### Setup

1. **Create Discord Application**
   - Visit https://discord.com/developers/applications
   - Click "New Application"
   - Name it "Security Ticket Bot"
   - Go to "Bot" tab
   - Click "Add Bot"

2. **Configure Bot**
   - Copy token
   - Enable "Message Content Intent" under Privileged Gateway Intents
   - In OAuth2 > URL Generator:
     - Select scopes: `bot`
     - Select permissions: `Send Messages`, `Embed Links`, `Read Message History`
     - Copy URL and invite bot to your Discord server

3. **Set Environment Variable**
   - Create `.env` file:
     ```env
     DISCORD_TOKEN=your_bot_token_here
     ```

4. **Run Bot**
   ```bash
   python discord_bot.py
   ```

### Discord Commands

#### Create Ticket
```
!create_ticket <title>|<description>|<priority>|<location>

Example:
!create_ticket Unauthorized Access|Multiple failed logins detected|critical|Main Gate
```

#### List Tickets
```
!tickets [status]

Status options: open, in_progress, resolved, closed, pending

Example:
!tickets open
```

#### View Ticket
```
!ticket <ticket_id>

Example:
!ticket 5
```

#### Assign Ticket
```
!assign <ticket_id> <staff_name>

Example:
!assign 5 John Doe
```

#### Update Status
```
!status <ticket_id> <new_status>

Status options: open, in_progress, resolved, closed, pending

Example:
!status 5 in_progress
```

#### View Statistics
```
!stats

Shows current ticket statistics
```

#### Check SLA Breaches
```
!breaches

Shows tickets open for >24 hours
```

#### Search Tickets
```
!search <keyword>

Example:
!search unauthorized access
```

### Features
- Color-coded embeds
- Emoji indicators
- Auto daily reports
- Error handling
- Formatted output

---

## 💻 CLI Interface

### Launch
```bash
python main.py
```

### Menu Options

1. **Create New Ticket**
   - Enter title, description, priority
   - Optional: location, category, tags

2. **List All Tickets**
   - View all tickets or filter by status/assignment

3. **View Ticket Details**
   - See full information and history

4. **Assign Ticket**
   - Assign ticket to staff member

5. **Update Ticket Status**
   - Change status: open, in_progress, resolved, closed, pending

6. **View Daily Statistics**
   - See ticket counts by status and priority

7. **Check SLA Breaches**
   - Identify tickets open >24 hours

8. **Search Tickets**
   - Find tickets by keyword

9. **Generate Report**
   - Create daily ticket report

0. **Exit**

---

## 🐍 Python API

### Basic Usage

```python
from src.bot import TicketBot

bot = TicketBot()
```

### Create Ticket
```python
result = bot.create_new_ticket(
    title="Security Alert",
    description="Suspicious activity detected",
    priority="high",
    created_by="admin",
    location="Perimeter A",
    category="incident_report",
    tags=["urgent", "investigation"]
)

ticket_id = result['ticket_id']
```

### List Tickets
```python
# All tickets
tickets = bot.list_tickets()

# By status
open_tickets = bot.list_tickets(status="open")

# Assigned to user
my_tickets = bot.list_tickets(assigned_to="john_doe")
```

### View Ticket
```python
result = bot.view_ticket(ticket_id=5)
ticket = result['ticket']
history = result['history']
```

### Assign Ticket
```python
bot.assign_ticket(
    ticket_id=5,
    assigned_to="jane_smith",
    assigned_by="admin"
)
```

### Update Status
```python
bot.update_status(
    ticket_id=5,
    new_status="in_progress",
    updated_by="admin"
)
```

### Get Statistics
```python
stats = bot.get_stats()
# Returns: {
#   "total_tickets": 15,
#   "today_created": 3,
#   "open": 8,
#   "in_progress": 4,
#   "resolved": 3,
#   "critical": 2,
#   "high": 5
# }
```

### Check SLA Breaches
```python
breaches = bot.get_sla_breaches()
for ticket in breaches['tickets']:
    print(f"Ticket #{ticket.id} open for >24 hours")
```

### Search Tickets
```python
results = bot.search_tickets("security")
```

### Generate Report
```python
report = bot.generate_report()
```

---

## 🗄️ Data Models

### Ticket Model
```python
@dataclass
class Ticket:
    id: int                           # Unique ID
    title: str                        # Ticket title
    description: str                  # Full description
    priority: TicketPriority         # LOW, MEDIUM, HIGH, CRITICAL
    status: TicketStatus             # OPEN, IN_PROGRESS, RESOLVED, CLOSED, PENDING
    assigned_to: Optional[str]       # Assigned staff member
    created_by: str                  # Creator name
    created_at: datetime             # Creation timestamp
    updated_at: datetime             # Last update timestamp
    resolved_at: Optional[datetime]  # Resolution timestamp
    location: Optional[str]          # Physical location
    category: Optional[str]          # Ticket category
    tags: Optional[list]             # Custom tags
```

### Enumerations
```python
class TicketStatus(Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"
    PENDING = "pending"

class TicketPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"
```

---

## 🗃️ Database Schema

### tickets table
| Column | Type | Notes |
|--------|------|-------|
| id | INTEGER PRIMARY KEY | Auto-increment |
| title | TEXT NOT NULL | Ticket title |
| description | TEXT NOT NULL | Full description |
| priority | TEXT NOT NULL | low, medium, high, critical |
| status | TEXT NOT NULL | open, in_progress, resolved, closed, pending |
| assigned_to | TEXT | Staff member name |
| created_by | TEXT NOT NULL | Creator name |
| created_at | TIMESTAMP NOT NULL | Creation time |
| updated_at | TIMESTAMP NOT NULL | Update time |
| resolved_at | TIMESTAMP | Resolution time |
| location | TEXT | Physical location |
| category | TEXT | Category |
| tags | TEXT | Comma-separated tags |

### ticket_history table
| Column | Type | Notes |
|--------|------|-------|
| id | INTEGER PRIMARY KEY | Auto-increment |
| ticket_id | INTEGER FOREIGN KEY | Reference to tickets |
| action | TEXT NOT NULL | Action performed |
| changed_by | TEXT NOT NULL | User who made change |
| old_value | TEXT | Previous value |
| new_value | TEXT | New value |
| timestamp | TIMESTAMP NOT NULL | Change time |

---

## 🧪 Testing

### Run Tests
```bash
python -m unittest tests.test_bot -v
```

### Test Coverage
- Ticket creation
- Ticket viewing
- Ticket listing
- Assignment
- Status updates
- Statistics generation
- Search functionality

---

## ⚙️ Configuration

### Environment Variables (.env)
```env
DATABASE_PATH=tickets.db
LOG_LEVEL=INFO
SLA_HOURS=24
DISCORD_TOKEN=your_bot_token_here
SECRET_KEY=your_secret_key_for_flask
FLASK_ENV=development
```

---

## 🔒 Security Considerations

1. **Change Default Passwords**
   - Edit `app.py` USERS dict for production

2. **Set SECRET_KEY**
   - Use strong random key in .env

3. **Use HTTPS**
   - In production, use SSL/TLS

4. **Discord Bot**
   - Don't commit token to version control
   - Use .env file only

5. **Database**
   - Regular backups recommended
   - Restrict file permissions

6. **Access Control**
   - Implement role-based access if needed
   - Audit all changes via history

---

## 📈 Scalability & Extensions

### Possible Enhancements
- Database migration to PostgreSQL
- Web API for third-party integration
- Mobile app (React Native)
- Email notifications
- SMS alerts
- Slack integration
- Advanced analytics dashboard
- Multi-site support
- Role-based permissions
- Attachment support
- Comments/notes on tickets
- Automated escalation
- SLA tracking dashboard

---

## 🐛 Troubleshooting

### Web Dashboard Won't Start
```bash
# Check Python installation
python --version

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check port 5000 not in use
netstat -ano | findstr :5000
```

### Discord Bot Not Responding
```bash
# Verify token in .env
# Check bot has permissions in server
# Ensure Message Content Intent is enabled
# Verify bot is online (show status in Discord)
```

### Database Issues
```bash
# Backup and reset database
mv tickets.db tickets.db.backup

# Recreate with fresh start
python -c "from src.bot import TicketBot; TicketBot()"
```

### Port Already in Use
```bash
# Windows: Find process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/macOS
lsof -i :5000
kill -9 <PID>
```

---

## 📞 Support & Help

### Documentation
- This file: Full documentation
- `README.md`: Quick overview
- `SETUP_GUIDE.md`: Detailed setup instructions
- Code comments: Implementation details

### Common Tasks

**How to create tickets in batch?**
Use the Python API with a loop or write a script.

**How to backup data?**
Copy `tickets.db` file to safe location.

**How to export data?**
Use Python API to extract data and export to CSV/JSON.

**How to customize appearance?**
Edit templates in `/templates` folder.

**How to add more users?**
Edit `USERS` dict in `app.py`.

---

## 📄 License

This project is provided as-is for security operations management.

---

## 🎯 Features Summary

### ✅ Implemented
- ✅ Ticket CRUD operations
- ✅ Priority management
- ✅ Status tracking
- ✅ Assignment system
- ✅ Search functionality
- ✅ Statistics & reports
- ✅ SLA monitoring
- ✅ Audit trail
- ✅ Web dashboard
- ✅ Discord integration
- ✅ CLI interface
- ✅ Unit tests
- ✅ Responsive design
- ✅ Data persistence

### 🚀 Future Features
- Multi-user permissions
- Attachment support
- Email notifications
- Mobile app
- API documentation
- Advanced analytics
- Automated workflows

---

**Last Updated:** December 14, 2025
**Version:** 1.0.0
**Status:** Production Ready ✨

---

