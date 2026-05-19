import discord
from discord.ext import commands
from ahk import AHK
import os
from dotenv import load_dotenv
import time

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID", "0"))

try:
    ahk = AHK()
except Exception as e:
    print(str(e) + "\nThis probably means you don't have AHK installed. Download it here: https://www.autohotkey.com")

COMMANDS = [
    "jump", "forward", "left", "right", "back",
    "flip forward", "flip backward", "flip right", "flip left",
    "flip backleft", "flip backright", "flip forwardright", "flip forwardleft",
]

bot = commands.Bot(command_prefix="plz", intents=discord.Intents.all())


@bot.event
async def on_ready():
    print("running...")
    channel = bot.get_channel(CHANNEL_ID)
    msg = "Listening to commands from this channel. Available commands:\n\n" + "\n".join(COMMANDS)
    await channel.send(msg)


@bot.event
async def on_message(msg):
    if msg.author.id == bot.user.id or msg.channel.id != CHANNEL_ID:
        return

    act = msg.content.lower()
    done = False

    if act == "jump":
        ahk.right_click()
        done = True

    elif act == "forward":
        ahk.key_down("w")
        time.sleep(0.5)
        ahk.key_up("w")
        done = True

    elif act == "right":
        ahk.key_down("w")
        ahk.key_down("d")
        time.sleep(0.5)
        ahk.key_up("d")
        ahk.key_up("w")
        done = True

    elif act == "left":
        ahk.key_down("w")
        ahk.key_down("a")
        time.sleep(0.5)
        ahk.key_up("a")
        ahk.key_up("w")
        done = True

    elif act == "back":
        ahk.key_down("s")
        time.sleep(0.5)
        ahk.key_up("s")
        done = True

    elif act == "flip forward":
        ahk.right_click()
        time.sleep(0.1)
        ahk.key_down("w")
        ahk.right_click()
        ahk.key_up("w")
        done = True

    elif act == "flip right":
        ahk.right_click()
        time.sleep(0.1)
        ahk.key_down("d")
        ahk.right_click()
        ahk.key_up("d")
        done = True

    elif act == "flip left":
        ahk.right_click()
        time.sleep(0.1)
        ahk.key_down("a")
        ahk.right_click()
        ahk.key_up("a")
        done = True

    elif act == "flip back":
        ahk.right_click()
        time.sleep(0.01)
        ahk.key_down("s")
        ahk.right_click()
        ahk.key_up("s")
        done = True

    elif act == "flip forwardright":
        ahk.right_click()
        time.sleep(0.01)
        ahk.key_down("w")
        ahk.key_down("d")
        ahk.right_click()
        ahk.key_up("d")
        ahk.key_up("w")
        done = True

    elif act == "flip forwardleft":
        ahk.right_click()
        time.sleep(0.01)
        ahk.key_down("w")
        ahk.key_down("a")
        ahk.right_click()
        ahk.key_up("a")
        ahk.key_up("w")
        done = True

    elif act == "flip backright":
        ahk.right_click()
        time.sleep(0.01)
        ahk.key_down("s")
        ahk.key_down("d")
        ahk.right_click()
        ahk.key_up("d")
        ahk.key_up("s")
        done = True

    elif act == "flip backleft":
        ahk.right_click()
        time.sleep(0.01)
        ahk.key_down("s")
        ahk.key_down("a")
        ahk.right_click()
        ahk.key_up("a")
        ahk.key_up("s")
        done = True

    if done:
        await msg.add_reaction("✅")
    else:
        await msg.add_reaction("❌")


bot.run(TOKEN)
