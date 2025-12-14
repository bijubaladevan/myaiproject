# Security Ticket Management Bot

A comprehensive bot for managing daily tickets in physical security systems. This system helps track, assign, and manage security-related tickets with priority levels, status tracking, and reporting capabilities.

## Features

- **Ticket Creation**: Create new security tickets with priority levels and categorization
- **Status Management**: Track tickets through OPEN, IN_PROGRESS, RESOLVED, and CLOSED states
- **Assignment**: Assign tickets to security staff members
- **Priority Levels**: Support for LOW, MEDIUM, HIGH, and CRITICAL priorities
- **Search & Filter**: Find tickets by status, priority, assigned user, or keyword
- **Daily Statistics**: Get daily overview of ticket metrics
- **SLA Monitoring**: Alert on tickets exceeding 24-hour SLA
- **History Tracking**: Complete audit trail of all ticket changes
- **Reporting**: Generate daily ticket reports

## Project Structure

```
security_ticket_bot/
├── src/
│   ├── models/
│   │   └── ticket.py          # Ticket data models
│   ├── database/
│   │   └── db.py              # SQLite database handler
│   ├── services/
│   │   └── ticket_service.py  # Business logic layer
│   ├── bot.py                 # Main bot class
│   └── __init__.py
├── tests/
│   └── test_bot.py            # Unit tests
├── main.py                    # CLI entry point
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation

1. **Clone or create the project**:
   ```bash
   cd security_ticket_bot
   ```

2. **Create virtual environment** (if not already done):
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Bot

```bash
python main.py
```

This launches an interactive CLI menu with the following options:

### Available Commands

1. **Create New Ticket**
   - Enter title, description, priority level
   - Optionally add location, category, and tags

2. **List All Tickets**
   - View all tickets or filter by status/assignment

3. **View Ticket Details**
   - See full ticket information and history

4. **Assign Ticket**
   - Assign ticket to a staff member

5. **Update Ticket Status**
   - Change ticket status (OPEN, IN_PROGRESS, RESOLVED, CLOSED, PENDING)

6. **View Daily Statistics**
   - Get ticket counts by status and priority

7. **Check SLA Breaches**
   - See tickets open for more than 24 hours

8. **Search Tickets**
   - Find tickets by keyword

9. **Generate Report**
   - Create daily ticket report

## Python API Usage

```python
from src.bot import TicketBot

# Initialize bot
bot = TicketBot()

# Create ticket
result = bot.create_new_ticket(
    title="Unauthorized Access Attempt",
    description="Multiple failed login attempts detected",
    priority="critical",
    created_by="security_admin",
    location="Front Gate",
    category="access_control",
    tags=["urgent", "investigation"]
)

# List tickets
tickets = bot.list_tickets(status="open")

# View ticket details
ticket_info = bot.view_ticket(ticket_id=1)

# Assign ticket
bot.assign_ticket(ticket_id=1, assigned_to="john_doe", assigned_by="admin")

# Update status
bot.update_status(ticket_id=1, new_status="in_progress", updated_by="john_doe")

# Get statistics
stats = bot.get_stats()

# Get SLA breaches
breaches = bot.get_sla_breaches()

# Search
results = bot.search_tickets("unauthorized")
```

## Database Schema

### tickets table
- `id`: Primary key
- `title`: Ticket title
- `description`: Detailed description
- `priority`: LOW, MEDIUM, HIGH, CRITICAL
- `status`: OPEN, IN_PROGRESS, RESOLVED, CLOSED, PENDING
- `assigned_to`: Staff member name
- `created_by`: Creator name
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp
- `resolved_at`: Resolution timestamp
- `location`: Physical location
- `category`: Ticket category
- `tags`: Comma-separated tags

### ticket_history table
- `id`: Primary key
- `ticket_id`: Foreign key to tickets
- `action`: Action performed
- `changed_by`: User who made change
- `old_value`: Previous value
- `new_value`: New value
- `timestamp`: Change timestamp

## Testing

Run unit tests:

```bash
python -m pytest tests/
```

Or using unittest:

```bash
python -m unittest tests.test_bot
```

## Dependencies

- `python-dotenv`: Environment variable management
- `sqlalchemy`: Database ORM (optional, currently using sqlite3)
- `discord.py`: Discord bot integration (optional)
- `python-telegram-bot`: Telegram bot integration (optional)
- `APScheduler`: Job scheduling for automated tasks (optional)

## Extension Ideas

1. **Discord/Telegram Integration**: Send ticket updates to messaging platforms
2. **Email Notifications**: Alert staff on critical tickets
3. **Web Dashboard**: Flask/Django web UI
4. **Mobile App**: React Native or Flutter mobile client
5. **Advanced Analytics**: Ticket metrics and trends
6. **Escalation Rules**: Automatic escalation based on time/priority
7. **Multi-site Support**: Manage tickets across multiple security sites
8. **Integration APIs**: Connect with existing security systems

## Configuration

Create a `.env` file for configuration:

```env
DATABASE_PATH=tickets.db
LOG_LEVEL=INFO
SLA_HOURS=24
```

## License

MIT License

## Support

For issues or questions, please refer to the documentation or create an issue in the project repository.
