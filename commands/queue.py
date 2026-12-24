from discord.ext import commands

from player import player


@commands.command()
async def queue(ctx):
    p = player(ctx)
    lines = [f"{i}. {s['title']}" for i, s in enumerate(list(p.queue)[:10], 1)]
    now = p.current["title"] if p.current else "-"
    await ctx.send(f"Now: **{now}**\n" + "\n".join(lines))


async def setup(bot):
    bot.add_command(queue)
