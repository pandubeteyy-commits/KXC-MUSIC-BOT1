async def setup(bot):
    async def on_ready():
        print(f"Bot online: {bot.user}")

    bot.add_listener(on_ready)
