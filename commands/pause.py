from discord.ext import commands


@commands.command()
async def pause(ctx):
    if ctx.voice_client:
        ctx.voice_client.pause()
        await ctx.send("⏸️ Pause")


async def setup(bot):
    bot.add_command(pause)
