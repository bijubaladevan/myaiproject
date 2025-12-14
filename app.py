"""
Flask Web Dashboard for Security Ticket Bot
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from datetime import datetime, timedelta
from functools import wraps
import os
from src.bot import TicketBot
from src.models.ticket import TicketStatus, TicketPriority

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
bot = TicketBot()

# Simple authentication
USERS = {
    'admin': 'admin123',
    'security': 'security123',
    'supervisor': 'supervisor123'
}

def login_required(f):
    """Login decorator"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page"""
    if 'username' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('dashboard'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in USERS and USERS[username] == password:
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard page"""
    result = bot.get_stats()
    if result['success']:
        stats = result['stats']
        sla_result = bot.get_sla_breaches()
        sla_count = sla_result['count'] if sla_result['success'] else 0
        
        return render_template('dashboard.html', 
                             stats=stats, 
                             sla_breaches=sla_count,
                             username=session['username'])
    return render_template('error.html', message='Error loading dashboard')

@app.route('/tickets')
@login_required
def tickets_list():
    """List all tickets"""
    status = request.args.get('status')
    assigned_to = request.args.get('assigned_to')
    
    if status:
        result = bot.list_tickets(status=status)
    elif assigned_to:
        result = bot.list_tickets(assigned_to=assigned_to)
    else:
        result = bot.list_tickets()
    
    tickets = result['tickets'] if result['success'] else []
    
    return render_template('tickets_list.html',
                         tickets=tickets,
                         username=session['username'],
                         selected_status=status,
                         selected_user=assigned_to)

@app.route('/ticket/<int:ticket_id>')
@login_required
def view_ticket(ticket_id):
    """View ticket details"""
    result = bot.view_ticket(ticket_id)
    
    if result['success']:
        ticket = result['ticket']
        history = result['history']
        return render_template('ticket_detail.html',
                             ticket=ticket,
                             history=history,
                             username=session['username'])
    
    return render_template('error.html', message=f'Ticket #{ticket_id} not found')

@app.route('/ticket/new', methods=['GET', 'POST'])
@login_required
def create_ticket():
    """Create new ticket"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        priority = request.form.get('priority')
        location = request.form.get('location')
        category = request.form.get('category')
        tags = request.form.get('tags', '').split(',')
        tags = [t.strip() for t in tags if t.strip()]
        
        result = bot.create_new_ticket(
            title=title,
            description=description,
            priority=priority,
            created_by=session['username'],
            location=location,
            category=category,
            tags=tags
        )
        
        if result['success']:
            return redirect(url_for('view_ticket', ticket_id=result['ticket_id']))
        else:
            return render_template('create_ticket.html', error=result['message'])
    
    return render_template('create_ticket.html', username=session['username'])

@app.route('/api/ticket/<int:ticket_id>/assign', methods=['POST'])
@login_required
def api_assign_ticket(ticket_id):
    """API endpoint to assign ticket"""
    data = request.get_json()
    assigned_to = data.get('assigned_to')
    
    result = bot.assign_ticket(ticket_id, assigned_to, session['username'])
    
    return jsonify(result)

@app.route('/api/ticket/<int:ticket_id>/status', methods=['POST'])
@login_required
def api_update_status(ticket_id):
    """API endpoint to update ticket status"""
    data = request.get_json()
    new_status = data.get('status')
    
    result = bot.update_status(ticket_id, new_status, session['username'])
    
    return jsonify(result)

@app.route('/api/ticket/<int:ticket_id>/priority', methods=['POST'])
@login_required
def api_update_priority(ticket_id):
    """API endpoint to update ticket priority"""
    data = request.get_json()
    new_priority = data.get('priority')
    
    result = bot.service.update_priority(ticket_id, new_priority, session['username'])
    
    return jsonify({
        "success": result,
        "message": f"Priority updated to {new_priority}"
    })

@app.route('/search')
@login_required
def search():
    """Search tickets"""
    keyword = request.args.get('q', '')
    
    if keyword:
        result = bot.search_tickets(keyword)
        tickets = result['tickets'] if result['success'] else []
    else:
        tickets = []
    
    return render_template('search.html',
                         tickets=tickets,
                         keyword=keyword,
                         username=session['username'])

@app.route('/reports')
@login_required
def reports():
    """Reports page"""
    report_result = bot.generate_report()
    
    if report_result['success']:
        report = report_result['report']
        open_tickets = bot.service.get_open_tickets()
        sla_breaches = bot.get_sla_breaches()
        
        return render_template('reports.html',
                             report=report,
                             open_tickets=open_tickets,
                             sla_breaches=sla_breaches['tickets'] if sla_breaches['success'] else [],
                             username=session['username'])
    
    return render_template('error.html', message='Error generating report')

@app.route('/api/stats')
@login_required
def api_stats():
    """API endpoint for statistics"""
    result = bot.get_stats()
    return jsonify(result)

@app.route('/api/sla-breaches')
@login_required
def api_sla_breaches():
    """API endpoint for SLA breaches"""
    result = bot.get_sla_breaches()
    return jsonify(result)

@app.route('/settings')
@login_required
def settings():
    """Settings page"""
    return render_template('settings.html', username=session['username'])

@app.errorhandler(404)
def not_found(error):
    """404 handler"""
    return render_template('error.html', message='Page not found'), 404

@app.errorhandler(500)
def server_error(error):
    """500 handler"""
    return render_template('error.html', message='Internal server error'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
