from discord.ext import commands

from player import player


@commands.command()
async def volume(ctx, level: int):
    p = player(ctx)
    p.volume = max(0, min(level, 100)) / 100
    if ctx.voice_client and ctx.voice_client.source:
        ctx.voice_client.source.volume = p.volume
    await ctx.send(f"🔊 Volume: {int(p.volume * 100)}%")


async def setup(bot):
    bot.add_command(volume)
