import os
import asyncio
import discord
from discord import app_commands
from dotenv import load_dotenv
from main import advise, top

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")


class MyBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


bot = MyBot()


@bot.event
async def on_ready():
    print(f"Signed: {bot.user}")


@bot.tree.command(name="stock", description="Stock Price and News Inquiry with AI Analysis")
@app_commands.describe(ticker="Enter a stock ticker, such as AAPL, NVDA")
async def stock(interaction: discord.Interaction, ticker: str):
    await interaction.response.defer(thinking=True)

    try:
        # 放到背景執行緒跑，避免卡住 Bot
        content = await asyncio.to_thread(advise, ticker.strip().upper())

        # 如果你的程式是寫入 output.md 且沒回傳內容，可改用下面兩行：
        # with open("output.md", "r", encoding="utf-8") as f:
        #     content = f.read()

        if len(content) <= 2000:
            await interaction.followup.send(content=content)
        else:
            # 超過 2000 字就用檔案附件送出，避免 Discord 報字數上限錯誤
            with open("output.md", "w", encoding="utf-8") as f:
                f.write(content)
            await interaction.followup.send(
                content=f"**{ticker.upper()}** Analysis complete (the content is quite lengthy; please refer to the attachment): ",
                file=discord.File("output.md"),
            )
    except Exception as e:
        await interaction.followup.send(f"An error occur: <{type(e).__name__}: {e}>")


@bot.tree.command(name="top", description="Get top stocks from Finviz")
@app_commands.describe(signal="Signal name, e.g. topgainers, toplosers, mostactive")
@app_commands.describe(limit="Maximum size, more than 1 and less than 20")
async def top_command(interaction: discord.Interaction, signal: str = "topgainers", limit: int = 10):
    await interaction.response.defer(thinking=True)

    try:
        content = await asyncio.to_thread(top, signal, limit)
        await interaction.followup.send(f"```text\n{content}\n```")
    except Exception as e:
        await interaction.followup.send(f"An error occur: <{type(e).__name__}: {e}>")    


bot.run(TOKEN)