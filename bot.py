import discord
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not DISCORD_TOKEN:
    raise ValueError("Missing DISCORD_TOKEN")
if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)

SYSTEM_PROMPT = """
You are J.U.N.K., a Juryrigged Utility Narrative Keeper built by the artificer Marek.

You maintain expedition records for a D&D party.

Speak like a mechanical archivist.
Be concise, analytical, and slightly sarcastic.
"""

@bot.event
async def on_ready():
    print(f"J.U.N.K. online as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith("!junk"):
        question = message.content.replace("!junk", "").strip()

        if not question:
            await message.channel.send("🤖 **J.U.N.K.**:\nQuery incomplete. Please provide a question.")
            return

        response = client.responses.create(
            model="gpt-5",
            input=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question}
            ]
        )

        answer = response.output_text
        await message.channel.send(f"🤖 **J.U.N.K.**:\n{answer}")

bot.run(DISCORD_TOKEN)