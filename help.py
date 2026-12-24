from discord.ext import commands


@commands.command(name="help")
async def help_command(ctx):
    names = sorted(c.name for c in ctx.bot.commands)
    await ctx.send("Commands: " + ", ".join(f"{ctx.prefix}{n}" for n in names))


async def setup(bot):
    bot.add_command(help_command)
