## 🌐 WEB DASHBOARD SETUP & USAGE

### Installation & Setup

1. **Install Flask dependencies**:
```bash
cd C:\Users\ADMIN\AI-2\security_ticket_bot
pip install -r requirements.txt
```

2. **Run the Flask app**:
```bash
python app.py
```

3. **Access the dashboard**:
   - Open browser: http://localhost:5000
   - Demo credentials:
     - Username: `admin` / Password: `admin123`
     - Username: `security` / Password: `security123`
     - Username: `supervisor` / Password: `supervisor123`

### Features

✅ **Dashboard** - Real-time ticket statistics and overview
✅ **Ticket Management** - Create, view, and list tickets
✅ **Search & Filter** - Find tickets by status, priority, or keyword
✅ **Ticket Details** - View full ticket information and history
✅ **Status Updates** - Change ticket status via dropdown
✅ **Priority Management** - Update ticket priority levels
✅ **Assignment** - Assign tickets to staff members
✅ **Reports** - Generate daily ticket reports
✅ **SLA Monitoring** - Track SLA breaches
✅ **Responsive Design** - Mobile-friendly interface

### Web Pages Available

- `/` - Dashboard with statistics
- `/dashboard` - Main dashboard (same as /)
- `/tickets` - List all tickets with filtering
- `/ticket/<id>` - View ticket details
- `/ticket/new` - Create new ticket
- `/search` - Search tickets
- `/reports` - Generate and view reports
- `/settings` - User settings and preferences
- `/login` - Login page
- `/logout` - Logout

### API Endpoints (for AJAX)

- `POST /api/ticket/<id>/assign` - Assign ticket
- `POST /api/ticket/<id>/status` - Update status
- `POST /api/ticket/<id>/priority` - Update priority
- `GET /api/stats` - Get statistics
- `GET /api/sla-breaches` - Get SLA breaches

---

## 🤖 DISCORD BOT SETUP & USAGE

### Prerequisites

1. Create a Discord bot:
   - Go to https://discord.com/developers/applications
   - Create a new application
   - Go to "Bot" tab and create a bot
   - Copy the token
   - Enable "Message Content Intent" under Privileged Gateway Intents

### Setup

1. **Set environment variable**:
   - Create/edit `.env` file:
   ```env
   DISCORD_TOKEN=your_bot_token_here
   ```

2. **Run Discord bot**:
```bash
python discord_bot.py
```

3. **Invite bot to your Discord server**:
   - Go to OAuth2 > URL Generator
   - Select scopes: `bot`
   - Select permissions: `Send Messages`, `Embed Links`, `Read Message History`
   - Use generated URL to invite

### Discord Commands

```bash
!create_ticket <title>|<description>|<priority>|<location>
# Example: !create_ticket Unauthorized Access|Multiple failed logins|critical|Main Gate

!tickets [status]
# Example: !tickets open
# Status options: open, in_progress, resolved, closed, pending

!ticket <id>
# Example: !ticket 1

!assign <ticket_id> <staff_name>
# Example: !assign 1 John Doe

!status <ticket_id> <new_status>
# Example: !status 1 in_progress

!stats
# Show daily statistics

!breaches
# Show SLA breaches

!search <keyword>
# Example: !search security
```

### Features

✅ Create tickets via Discord
✅ List and view ticket details
✅ Assign tickets to staff
✅ Update ticket status and priority
✅ View statistics
✅ Check SLA breaches
✅ Search tickets
✅ Auto daily reports
✅ Formatted embeds with colors
✅ Error handling

---

## 📝 CLI BOT USAGE

Run the command-line interface:

```bash
python main.py
```

Interactive menu options:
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

---

## 🔧 PYTHON API USAGE

```python
from src.bot import TicketBot

# Initialize
bot = TicketBot()

# Create ticket
result = bot.create_new_ticket(
    title="Unauthorized Access",
    description="Multiple failed login attempts",
    priority="critical",
    created_by="admin",
    location="Main Gate",
    category="access_control",
    tags=["urgent", "security"]
)
print(result['ticket_id'])  # Get ticket ID

# List tickets
tickets = bot.list_tickets(status="open")
print(f"Found {len(tickets)} open tickets")

# View ticket
ticket_info = bot.view_ticket(1)
print(ticket_info['ticket'].title)

# Assign ticket
bot.assign_ticket(
    ticket_id=1,
    assigned_to="john_doe",
    assigned_by="admin"
)

# Update status
bot.update_status(
    ticket_id=1,
    new_status="in_progress",
    updated_by="admin"
)

# Get statistics
stats = bot.get_stats()
print(f"Total: {stats['stats']['total_tickets']}")
print(f"Open: {stats['stats']['open']}")
print(f"Critical: {stats['stats']['critical']}")

# Check SLA breaches
breaches = bot.get_sla_breaches()
for ticket in breaches['tickets']:
    print(f"Ticket #{ticket.id} open for > 24 hours")

# Search tickets
results = bot.search_tickets("security")

# Generate report
report = bot.generate_report()
print(report['report'])
```

---

## 🗄️ DATABASE

SQLite database with two tables:

**tickets** table:
- id, title, description, priority, status
- assigned_to, created_by, created_at, updated_at
- resolved_at, location, category, tags

**ticket_history** table:
- id, ticket_id, action, changed_by
- old_value, new_value, timestamp

Database location: `tickets.db`

---

## 📊 RUNNING ALL SERVICES TOGETHER

Terminal 1 - Web Dashboard:
```bash
python app.py
# Access at http://localhost:5000
```

Terminal 2 - Discord Bot:
```bash
python discord_bot.py
```

Terminal 3 - CLI Interface:
```bash
python main.py
```

All three can run simultaneously!

---

## 🧪 TESTING

Run unit tests:
```bash
python -m unittest tests.test_bot
```

---

## 📚 Configuration

Edit `.env` file for settings:
```env
DATABASE_PATH=tickets.db
LOG_LEVEL=INFO
SLA_HOURS=24
DISCORD_TOKEN=your_token_here
SECRET_KEY=your_secret_key
```

---

## 🔒 Security Notes

- Change default passwords in `app.py`
- Set `SECRET_KEY` in `.env` for production
- Use HTTPS in production
- Restrict Discord bot permissions
- Keep database backed up

---

## 📞 Support

All three interfaces (Web, Discord, CLI) connect to the same database, so:
- Create ticket in web → See it in Discord and CLI
- Assign in Discord → Updated in web and CLI
- Update status in CLI → Reflected everywhere

Enjoy managing your security tickets!
