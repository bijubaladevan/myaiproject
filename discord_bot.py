"""
Discord Bot for Security Ticket Management
"""

import discord
from discord.ext import commands, tasks
from datetime import datetime
import os
from dotenv import load_dotenv
from src.bot import TicketBot
from src.models.ticket import TicketStatus, TicketPriority

load_dotenv()

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)
ticket_bot = TicketBot()

# Configuration
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
ADMIN_ROLE = 'Security Admin'
STAFF_ROLE = 'Security Staff'

class TicketCog(commands.Cog):
    """Cog for ticket management commands"""
    
    def __init__(self, bot):
        self.bot = bot
        self.ticket_bot = TicketBot()
        self.daily_report.start()
    
    @commands.command(name='create_ticket', help='Create a new security ticket')
    async def create_ticket(self, ctx, *, args=None):
        """Create a new ticket
        
        Usage: !create_ticket title|description|priority|location
        Example: !create_ticket Unauthorized Access|Multiple login attempts|critical|Main Gate
        """
        if not args:
            await ctx.send("❌ Usage: !create_ticket title|description|priority|location")
            return
        
        try:
            parts = args.split('|')
            if len(parts) < 3:
                await ctx.send("❌ Please provide: title|description|priority|location")
                return
            
            title = parts[0].strip()
            description = parts[1].strip()
            priority = parts[2].strip().lower()
            location = parts[3].strip() if len(parts) > 3 else None
            
            result = self.ticket_bot.create_new_ticket(
                title=title,
                description=description,
                priority=priority,
                created_by=ctx.author.name,
                location=location
            )
            
            if result['success']:
                embed = discord.Embed(
                    title=f"✅ Ticket Created",
                    description=f"**ID:** #{result['ticket_id']}\n**Title:** {title}\n**Priority:** {priority.upper()}",
                    color=discord.Color.green(),
                    timestamp=datetime.now()
                )
                embed.set_footer(text=f"Created by {ctx.author.name}")
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"❌ Error: {result['message']}")
        
        except Exception as e:
            await ctx.send(f"❌ Error creating ticket: {str(e)}")
    
    @commands.command(name='tickets', help='List tickets')
    async def list_tickets(self, ctx, status: str = None):
        """List tickets
        
        Usage: !tickets [status]
        Statuses: open, in_progress, resolved, closed, pending
        """
        try:
            result = self.ticket_bot.list_tickets(status=status)
            
            if result['success'] and result['count'] > 0:
                tickets = result['tickets'][:10]  # Show first 10
                
                embed = discord.Embed(
                    title=f"📋 Tickets ({result['count']} total)",
                    color=discord.Color.blue(),
                    timestamp=datetime.now()
                )
                
                for ticket in tickets:
                    status_emoji = {
                        'open': '🔴',
                        'in_progress': '🟡',
                        'resolved': '🟢',
                        'closed': '⚫',
                        'pending': '⚪'
                    }.get(ticket.status.value, '❓')
                    
                    priority_emoji = {
                        'critical': '🔴',
                        'high': '🟠',
                        'medium': '🟡',
                        'low': '🟢'
                    }.get(ticket.priority.value, '❓')
                    
                    embed.add_field(
                        name=f"{status_emoji} #{ticket.id} - {ticket.title}",
                        value=f"Priority: {priority_emoji} {ticket.priority.value.upper()}\nAssigned: {ticket.assigned_to or 'Unassigned'}",
                        inline=False
                    )
                
                await ctx.send(embed=embed)
            else:
                await ctx.send("📭 No tickets found")
        
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @commands.command(name='ticket', help='View ticket details')
    async def view_ticket(self, ctx, ticket_id: int):
        """View ticket details
        
        Usage: !ticket <id>
        """
        try:
            result = self.ticket_bot.view_ticket(ticket_id)
            
            if result['success']:
                ticket = result['ticket']
                
                color_map = {
                    'critical': discord.Color.red(),
                    'high': discord.Color.orange(),
                    'medium': discord.Color.yellow(),
                    'low': discord.Color.green()
                }
                
                embed = discord.Embed(
                    title=f"🎫 Ticket #{ticket.id}",
                    description=ticket.title,
                    color=color_map.get(ticket.priority.value, discord.Color.blue()),
                    timestamp=datetime.now()
                )
                
                embed.add_field(name="Description", value=ticket.description, inline=False)
                embed.add_field(name="Priority", value=ticket.priority.value.upper(), inline=True)
                embed.add_field(name="Status", value=ticket.status.value.upper(), inline=True)
                embed.add_field(name="Assigned To", value=ticket.assigned_to or "Unassigned", inline=True)
                embed.add_field(name="Created By", value=ticket.created_by, inline=True)
                embed.add_field(name="Location", value=ticket.location or "N/A", inline=True)
                embed.add_field(name="Category", value=ticket.category or "N/A", inline=True)
                embed.add_field(name="Created", value=ticket.created_at.strftime("%Y-%m-%d %H:%M:%S"), inline=True)
                
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"❌ {result['message']}")
        
        except ValueError:
            await ctx.send("❌ Invalid ticket ID")
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @commands.command(name='assign', help='Assign ticket')
    async def assign_ticket(self, ctx, ticket_id: int, *, assigned_to: str):
        """Assign ticket to staff member
        
        Usage: !assign <ticket_id> <staff_name>
        """
        try:
            result = self.ticket_bot.assign_ticket(ticket_id, assigned_to, ctx.author.name)
            
            if result['success']:
                embed = discord.Embed(
                    title="✅ Ticket Assigned",
                    description=f"Ticket #{ticket_id} assigned to {assigned_to}",
                    color=discord.Color.green(),
                    timestamp=datetime.now()
                )
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"❌ {result['message']}")
        
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @commands.command(name='status', help='Update ticket status')
    async def update_status(self, ctx, ticket_id: int, new_status: str):
        """Update ticket status
        
        Usage: !status <ticket_id> <status>
        Status options: open, in_progress, resolved, closed, pending
        """
        try:
            result = self.ticket_bot.update_status(ticket_id, new_status.lower(), ctx.author.name)
            
            if result['success']:
                embed = discord.Embed(
                    title="✅ Status Updated",
                    description=f"Ticket #{ticket_id} status: {new_status.upper()}",
                    color=discord.Color.green(),
                    timestamp=datetime.now()
                )
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"❌ {result['message']}")
        
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @commands.command(name='stats', help='Show ticket statistics')
    async def show_stats(self, ctx):
        """Show ticket statistics"""
        try:
            result = self.ticket_bot.get_stats()
            
            if result['success']:
                stats = result['stats']
                
                embed = discord.Embed(
                    title="📊 Ticket Statistics",
                    color=discord.Color.purple(),
                    timestamp=datetime.now()
                )
                
                embed.add_field(name="Total Tickets", value=stats['total_tickets'], inline=True)
                embed.add_field(name="Created Today", value=stats['today_created'], inline=True)
                embed.add_field(name="⚫ Open", value=stats['open'], inline=True)
                embed.add_field(name="🟡 In Progress", value=stats['in_progress'], inline=True)
                embed.add_field(name="🟢 Resolved", value=stats['resolved'], inline=True)
                embed.add_field(name="🔴 Critical", value=stats['critical'], inline=True)
                embed.add_field(name="🟠 High Priority", value=stats['high'], inline=True)
                
                await ctx.send(embed=embed)
            else:
                await ctx.send(f"❌ Error: {result['message']}")
        
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @commands.command(name='breaches', help='Show SLA breaches')
    async def show_breaches(self, ctx):
        """Show tickets with SLA breaches"""
        try:
            result = self.ticket_bot.get_sla_breaches()
            
            if result['success']:
                if result['count'] > 0:
                    embed = discord.Embed(
                        title=f"⚠️ SLA Breaches ({result['count']})",
                        description="Tickets open for more than 24 hours",
                        color=discord.Color.red(),
                        timestamp=datetime.now()
                    )
                    
                    for ticket in result['tickets'][:5]:
                        hours_open = (datetime.now() - ticket.created_at).total_seconds() / 3600
                        embed.add_field(
                            name=f"#{ticket.id} - {ticket.title}",
                            value=f"Open for {hours_open:.1f}hours\nPriority: {ticket.priority.value.upper()}",
                            inline=False
                        )
                    
                    await ctx.send(embed=embed)
                else:
                    await ctx.send("✅ No SLA breaches detected!")
            else:
                await ctx.send(f"❌ Error: {result['message']}")
        
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @commands.command(name='search', help='Search tickets')
    async def search_tickets(self, ctx, *, keyword: str):
        """Search tickets by keyword
        
        Usage: !search <keyword>
        """
        try:
            result = self.ticket_bot.search_tickets(keyword)
            
            if result['success'] and result['count'] > 0:
                embed = discord.Embed(
                    title=f"🔍 Search Results ({result['count']})",
                    color=discord.Color.blue(),
                    timestamp=datetime.now()
                )
                
                for ticket in result['tickets'][:5]:
                    embed.add_field(
                        name=f"#{ticket.id} - {ticket.title}",
                        value=f"Status: {ticket.status.value} | Priority: {ticket.priority.value}",
                        inline=False
                    )
                
                await ctx.send(embed=embed)
            else:
                await ctx.send("❌ No results found")
        
        except Exception as e:
            await ctx.send(f"❌ Error: {str(e)}")
    
    @tasks.loop(hours=24)
    async def daily_report(self):
        """Send daily report"""
        try:
            report_result = self.ticket_bot.generate_report()
            
            if report_result['success']:
                report = report_result['report']
                stats = report['summary']
                
                # Find a channel to send report (you can configure this)
                for guild in self.bot.guilds:
                    for channel in guild.text_channels:
                        if 'security' in channel.name.lower() or 'reports' in channel.name.lower():
                            embed = discord.Embed(
                                title="📋 Daily Ticket Report",
                                color=discord.Color.blue(),
                                timestamp=datetime.now()
                            )
                            
                            embed.add_field(name="Total Tickets", value=stats['total_tickets'], inline=True)
                            embed.add_field(name="Created Today", value=stats['today_created'], inline=True)
                            embed.add_field(name="Open", value=stats['open'], inline=True)
                            embed.add_field(name="In Progress", value=stats['in_progress'], inline=True)
                            embed.add_field(name="Resolved", value=stats['resolved'], inline=True)
                            embed.add_field(name="Critical", value=report['top_priorities']['critical'], inline=True)
                            embed.add_field(name="SLA Breaches", value=report['sla_breaches'], inline=True)
                            
                            await channel.send(embed=embed)
                            break
        except Exception as e:
            print(f"Error in daily report: {str(e)}")
    
    @daily_report.before_loop
    async def before_daily_report(self):
        await self.bot.wait_until_ready()

@bot.event
async def on_ready():
    """Bot ready event"""
    print(f'✅ Discord bot logged in as {bot.user}')
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name='security tickets'))

@bot.event
async def on_command_error(ctx, error):
    """Error handler"""
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ Missing argument: {error.param}")
    elif isinstance(error, commands.CommandNotFound):
        await ctx.send("❌ Command not found. Use `!help` for available commands")
    else:
        await ctx.send(f"❌ Error: {str(error)}")

async def main():
    """Main function"""
    await bot.add_cog(TicketCog(bot))
    
    if DISCORD_TOKEN:
        await bot.start(DISCORD_TOKEN)
    else:
        print("❌ DISCORD_TOKEN not found in environment variables")

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
