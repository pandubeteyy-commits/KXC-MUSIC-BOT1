from discord.ext import commands

from player import players


@commands.command()
async def stop(ctx):
    players.pop(ctx.guild.id, None)
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("👋 Bye")


async def setup(bot):
    bot.add_command(stop)
