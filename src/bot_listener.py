import os
import discord
from discord.ext import commands, tasks
from dotenv import load_dotenv
from src.data_store import DataStore
from src.recap_ai import RecapAI

load_dotenv()

class CommunityTrackerBot(commands.Bot):
    def __init__(self, command_prefix="!"):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix=command_prefix, intents=intents)
        
        self.store = DataStore()
        self.ai = RecapAI()
        self.target_channel_id = int(os.getenv("TARGET_CHANNEL_ID", "0"))

    async def on_ready(self):
        print(f"Logged in as {self.user}")
        self.daily_recap_task.start()

    async def on_message(self, message):
        # Ignore bot messages
        if message.author == self.user:
            return
            
        # Only process target channel if set
        if self.target_channel_id and message.channel.id != self.target_channel_id:
            return
            
        # Add to store
        self.store.add_message(message.channel.id, message.author.name, message.content)
        await self.process_commands(message)
        
    @commands.command()
    async def force_recap(self, ctx):
        """Force a recap generation for debugging."""
        if not ctx.author.guild_permissions.administrator:
            await ctx.send("Only admins can force a recap.")
            return
            
        await ctx.send("Generating recap...")
        messages = self.store.get_messages(ctx.channel.id)
        recap = self.ai.generate_recap(messages)
        
        # Split if too long for Discord (2000 chars)
        for chunk in [recap[i:i+1900] for i in range(0, len(recap), 1900)]:
            await ctx.send(chunk)
            
        # Do not clear on force, let the daily cycle handle it

    @tasks.loop(hours=24)
    async def daily_recap_task(self):
        if not self.target_channel_id:
            return
            
        channel = self.get_channel(self.target_channel_id)
        if channel:
            print("Running scheduled daily recap...")
            messages = self.store.get_messages(self.target_channel_id)
            recap = self.ai.generate_recap(messages)
            
            for chunk in [recap[i:i+1900] for i in range(0, len(recap), 1900)]:
                await channel.send(chunk)
                
            self.store.clear(self.target_channel_id)

    @daily_recap_task.before_loop
    async def before_daily_recap(self):
        await self.wait_until_ready()

def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        print("DISCORD_TOKEN not found in .env. Exiting.")
        return
        
    bot = CommunityTrackerBot()
    bot.run(token)

if __name__ == "__main__":
    main()
