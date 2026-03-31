import discord
from discord import app_commands
from discord.ext import commands
import os

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class DownloadView(discord.ui.View):
    def __init__(self, file_url):
        super().__init__()
        self.add_item(discord.ui.Button(
            label="Download",
            url=file_url
        ))

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"ログイン: {bot.user}")

@bot.tree.command(name="file-send", description="ファイル送信")
@app_commands.describe(file="ファイル")
async def file_send(interaction: discord.Interaction, file: discord.Attachment):
    
    view = DownloadView(file.url)
    
    await interaction.response.send_message(
        content=f"{file.filename} を送信しました",
        view=view
    )

bot.run(os.getenv("TOKEN"))
