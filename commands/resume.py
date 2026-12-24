from discord.ext import commands


@commands.command()
async def resume(ctx):
    if ctx.voice_client:
        ctx.voice_client.resume()
        await ctx.send("▶️ Resume")


async def setup(bot):
    bot.add_command(resume)
