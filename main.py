import os
import asyncio
import discord
from discord.ext import commands
from database import db_init

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"🩸 Assi Slashi V4 is ONLINE: {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"[+] Synced {len(synced)} commands.")
    except Exception as e:
        print(f"[-] Sync failed: {e}")

async def main():
    db_init()
    await bot.load_extension("cogs.shop")
    await bot.load_extension("cogs.spam")
    await bot.start(DISCORD_TOKEN)

if __name__ == "__main__":
    asyncio.run(main())