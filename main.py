from pathlib import Path

import discord
from discord.ext import commands

import config

ROOT = Path(__file__).parent


class MusicBot(commands.Bot):
    async def setup_hook(self):
        for folder in ("commands", "events"):
            for file in sorted((ROOT / folder).rglob("*.py")):
                name = ".".join(file.relative_to(ROOT).with_suffix("").parts)
                await self.load_extension(name)


intents = discord.Intents.default()
intents.message_content = True
bot = MusicBot(command_prefix=config.PREFIX, intents=intents, help_command=None)

if __name__ == "__main__":
    bot.run(config.TOKEN or input("Bot token paste cheyandi: ").strip())
