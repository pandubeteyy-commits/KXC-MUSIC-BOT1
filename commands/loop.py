from discord.ext import commands

from player import player


@commands.command()
async def loop(ctx):
    p = player(ctx)
    p.loop = not p.loop
    await ctx.send(f"🔁 Loop: {'ON' if p.loop else 'OFF'}")


async def setup(bot):
    bot.add_command(loop)
