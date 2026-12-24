import asyncio

from discord.ext import commands

from player import extract, play_next, player


@commands.command(aliases=["p"])
async def play(ctx, *, query: str):
    if not ctx.author.voice:
        return await ctx.send("Mundu voice channel lo join avvandi.")
    if not ctx.voice_client:
        await ctx.author.voice.channel.connect(self_deaf=True)
    async with ctx.typing():
        try:
            info = await asyncio.to_thread(extract, query)
        except Exception as e:
            print(e)
            return await ctx.send("❌ Paata dorakaledu. Terminal lo error chudandi.")
    player(ctx).queue.append({"title": info["title"], "url": info["webpage_url"]})
    await ctx.send(f"✅ Queue lo add ayyindi: **{info['title']}**")
    await play_next(ctx)


async def setup(bot):
    bot.add_command(play)
