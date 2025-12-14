# 🚀 Quick Reference - Security Ticket Bot

## 📋 File Checklist
- ✅ `src/models/ticket.py` - Data models
- ✅ `src/database/db.py` - Database handler
- ✅ `src/services/ticket_service.py` - Business logic
- ✅ `src/bot.py` - Bot orchestration
- ✅ `app.py` - Flask web app
- ✅ `discord_bot.py` - Discord bot
- ✅ `main.py` - CLI interface
- ✅ `templates/` - 9 HTML templates
- ✅ `tests/test_bot.py` - Unit tests
- ✅ `requirements.txt` - Dependencies
- ✅ `.env.example` - Configuration template
- ✅ `run.bat` - Windows launcher
- ✅ `run.sh` - Linux/macOS launcher
- ✅ `README.md` - Overview
- ✅ `SETUP_GUIDE.md` - Detailed setup
- ✅ `DOCUMENTATION.md` - Complete docs

## 🎯 Start Here

### Step 1: Install Dependencies
```bash
cd C:\Users\ADMIN\AI-2\security_ticket_bot
pip install -r requirements.txt
```

### Step 2: Choose Your Interface

#### Option A: Web Dashboard 🌐
```bash
python app.py
# Visit: http://localhost:5000
# Login: admin / admin123
```

#### Option B: Discord Bot 🤖
```bash
# 1. Set DISCORD_TOKEN in .env
# 2. Run:
python discord_bot.py
```

#### Option C: CLI Interface 💻
```bash
python main.py
```

#### Option D: Automated Launcher
```bash
run.bat        # Windows
./run.sh       # Linux/macOS
```

## 💾 Database

**Location:** `tickets.db` (auto-created)
**Type:** SQLite
**Tables:** `tickets`, `ticket_history`

## 🔧 APIs & Commands

### Web Dashboard Routes
```
GET  /                    # Home
POST /login              # Login
GET  /dashboard          # Dashboard
GET  /tickets            # List tickets
GET  /ticket/<id>        # View ticket
GET  /ticket/new         # Create form
POST /api/ticket/<id>/assign    # Assign
POST /api/ticket/<id>/status    # Update status
```

### Discord Commands
```
!create_ticket title|desc|priority|location
!tickets [status]
!ticket <id>
!assign <id> <name>
!status <id> <status>
!stats
!breaches
!search <keyword>
```

### CLI Menu
```
1. Create New Ticket
2. List All Tickets
3. View Ticket Details
4. Assign Ticket
5. Update Ticket Status
6. View Daily Statistics
7. Check SLA Breaches
8. Search Tickets
9. Generate Report
0. Exit
```

## 📊 Ticket States

**Status:**
- OPEN - Newly created
- IN_PROGRESS - Being worked on
- RESOLVED - Issue fixed
- CLOSED - Ticket archived
- PENDING - Waiting for info

**Priority:**
- LOW - Non-urgent
- MEDIUM - Normal
- HIGH - Urgent
- CRITICAL - Immediate action needed

## 🐍 Python Quick API

```python
from src.bot import TicketBot

bot = TicketBot()

# Create
ticket_id = bot.create_new_ticket(
    "Title", "Desc", "high", "admin"
)['ticket_id']

# List
tickets = bot.list_tickets()
open_tickets = bot.list_tickets(status="open")

# View
info = bot.view_ticket(ticket_id)

# Update
bot.assign_ticket(ticket_id, "john", "admin")
bot.update_status(ticket_id, "in_progress", "admin")

# Stats
stats = bot.get_stats()

# Search
results = bot.search_tickets("keyword")
```

## 🧪 Testing

```bash
python -m unittest tests.test_bot -v
```

## 📁 Project Layout

```
security_ticket_bot/
├── src/              # Core application
├── templates/        # Web UI
├── tests/            # Unit tests
├── app.py            # Web app
├── discord_bot.py    # Discord bot
├── main.py           # CLI
├── run.bat/run.sh    # Launchers
└── requirements.txt  # Dependencies
```

## 🔐 Credentials

### Web Dashboard
| User | Password |
|------|----------|
| admin | admin123 |
| security | security123 |
| supervisor | supervisor123 |

**⚠️ Change in production!**

## ⚡ Tips & Tricks

### Run All Three Simultaneously
```powershell
# Terminal 1
python app.py

# Terminal 2
python discord_bot.py

# Terminal 3
python main.py
```

### Create Tickets Programmatically
```python
tickets = [
    ("Alert 1", "Description 1", "high", "admin"),
    ("Alert 2", "Description 2", "critical", "admin"),
]

for title, desc, priority, creator in tickets:
    bot.create_new_ticket(title, desc, priority, creator)
```

### Backup Database
```bash
copy tickets.db tickets.db.backup
```

### Export Statistics
```python
import json
stats = bot.get_stats()
print(json.dumps(stats, indent=2))
```

### Search Multiple Keywords
```python
for keyword in ["security", "access", "alarm"]:
    results = bot.search_tickets(keyword)
    print(f"{keyword}: {len(results)} results")
```

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 5000 in use | `netstat -ano \| findstr :5000` then kill process |
| Discord token error | Check `.env` file has valid token |
| Module not found | Run `pip install -r requirements.txt` again |
| Database locked | Close other instances and try again |
| Login failed | Check credentials in `app.py` USERS dict |

## 📚 Documentation Files

- **README.md** - Project overview
- **SETUP_GUIDE.md** - Detailed setup & usage
- **DOCUMENTATION.md** - Complete documentation
- **This file** - Quick reference

## 🎁 What You Get

✅ **Ticket Management** - Create, view, edit, delete
✅ **Status Tracking** - 5 states for each ticket
✅ **Priority Levels** - 4 priority tiers
✅ **Assignment** - Assign to staff
✅ **Search** - Find tickets quickly
✅ **Statistics** - Real-time metrics
✅ **SLA Monitoring** - Alert on >24hr tickets
✅ **Audit Trail** - Complete change history
✅ **Web Interface** - Beautiful dashboard
✅ **Discord Bot** - Team collaboration
✅ **CLI Tool** - Command-line power user
✅ **Database** - Persistent SQLite storage
✅ **Unit Tests** - Quality assurance
✅ **Documentation** - Comprehensive guides

## 🚀 Next Steps

1. ✅ Install dependencies: `pip install -r requirements.txt`
2. ✅ Choose interface (web/discord/cli)
3. ✅ Start using the bot
4. ✅ Create tickets
5. ✅ Assign and track
6. ✅ Generate reports

## 📞 Quick Commands Cheat Sheet

### Windows Terminal
```powershell
# Activate venv
.\venv\Scripts\Activate.ps1

# Run web app
python app.py

# Run discord bot
python discord_bot.py

# Run CLI
python main.py

# Run tests
python -m unittest tests.test_bot
```

### Linux/macOS Terminal
```bash
# Activate venv
source venv/bin/activate

# Run web app
python app.py

# Run discord bot
python discord_bot.py

# Run CLI
python main.py

# Run tests
python -m unittest tests.test_bot
```

## 🎯 Ready to Go!

You now have a complete, production-ready security ticket management system with three interfaces. Choose the one that works best for your team:

- **Web Dashboard** - Full-featured GUI with real-time updates
- **Discord Bot** - Integrated with your team's chat
- **CLI Tool** - Fast, scriptable command-line interface

All three share the same database, so you can use multiple interfaces simultaneously!

**Happy ticket tracking! 🎉**

---
*Security Ticket Bot v1.0.0 | December 2025*
