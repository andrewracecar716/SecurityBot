import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"[+] Logged in as {bot.user}")

@bot.event
async def on_member_join(member):
    print(f"[SECURITY] New member joined: {member}")

@bot.command()
@commands.has_permissions(administrator=True)
async def ping(ctx):
    await ctx.send("pong 🛡️")

bot.run(TOKEN)
