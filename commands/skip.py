from discord.ext import commands

from player import player


@commands.command()
async def skip(ctx):
    player(ctx).current = None
    if ctx.voice_client:
        ctx.voice_client.stop()
        await ctx.send("⏭️ Skip")


async def setup(bot):
    bot.add_command(skip)
