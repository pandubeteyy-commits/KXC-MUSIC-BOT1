import discord


class Controls(discord.ui.View):
    def __init__(self, ctx):
        super().__init__(timeout=None)
        self.ctx = ctx

    async def interaction_check(self, interaction):
        vc = self.ctx.voice_client
        voice = interaction.user.voice
        if vc and voice and voice.channel == vc.channel:
            return True
        await interaction.response.send_message("Bot unna voice channel lo join avvandi.", ephemeral=True)
        return False

    async def run(self, interaction, name):
        await interaction.response.defer()
        await self.ctx.invoke(self.ctx.bot.get_command(name))

    @discord.ui.button(label="Pause / Resume", style=discord.ButtonStyle.primary)
    async def toggle(self, interaction, button):
        await self.run(interaction, "resume" if self.ctx.voice_client.is_paused() else "pause")

    @discord.ui.button(label="Skip")
    async def skip(self, interaction, button):
        await self.run(interaction, "skip")

    @discord.ui.button(label="Loop")
    async def loop(self, interaction, button):
        await self.run(interaction, "loop")

    @discord.ui.button(label="Stop", style=discord.ButtonStyle.danger)
    async def stop_music(self, interaction, button):
        await self.run(interaction, "stop")
