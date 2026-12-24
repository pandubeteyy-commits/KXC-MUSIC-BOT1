import os

TOKEN = os.environ.get("DISCORD_TOKEN")
PREFIX = "!"
VOLUME = 0.5
YDL = {"format": "bestaudio/best", "noplaylist": True, "quiet": True,
       "default_search": "ytsearch1"}
FFMPEG = {"before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
          "options": "-vn"}
