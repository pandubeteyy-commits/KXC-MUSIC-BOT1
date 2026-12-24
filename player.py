import asyncio
from collections import deque

import discord
import yt_dlp

import config
from buttons.controls import Controls

players = {}


class Player:
    def __init__(self):
        self.queue = deque()
        self.current = None
        self.loop = False
        self.volume = config.VOLUME
        self.lock = asyncio.Lock()


def player(ctx):
    return players.setdefault(ctx.guild.id, Player())


def extract(query):
    with yt_dlp.YoutubeDL(config.YDL) as ydl:
        info = ydl.extract_info(query, download=False)
    if "entries" in info:
        if not info["entries"]:
            raise ValueError("Paata dorakaledu")
        info = info["entries"][0]
    return info


async def play_next(ctx):
    p = player(ctx)
    async with p.lock:
        vc = ctx.voice_client
        if not vc or not vc.is_connected() or vc.is_playing() or vc.is_paused():
            return
        while True:
            if not (p.loop and p.current):
                if not p.queue:
                    p.current = None
                    return
                p.current = p.queue.popleft()
            try:
                # stream links expire, so fetch a fresh one just before playing
                info = await asyncio.to_thread(extract, p.current["url"])
                source = discord.PCMVolumeTransformer(
                    discord.FFmpegPCMAudio(info["url"], **config.FFMPEG), volume=p.volume)

                def after(error):
                    if error:
                        print("Player error:", error)
                    asyncio.run_coroutine_threadsafe(play_next(ctx), ctx.bot.loop)

                vc.play(source, after=after)
                break
            except Exception as e:
                print(e)
                await ctx.send(f"❌ Play avvaledu: **{p.current['title']}**")
                p.current = None
        await ctx.send(f"🎶 Now playing: **{p.current['title']}**", view=Controls(ctx))


