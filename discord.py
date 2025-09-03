import discord
from discord.ext import commands
import os
import subprocess

TOKEN = "YOUR_DISCORD_BOT_TOKEN"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="veb ", intents=intents)
@bot.command()
async def edit(ctx, effect: str, value: str):
    await ctx.send("Send the video file!")
    msg = await bot.wait_for("message", check=lambda m: m.author == ctx.author and m.attachments)
    
    url = msg.attachments[0].url
    input_file = "input.mp4"
    output_file = "output.mp4"
    
    # Download video
    await msg.attachments[0].save(input_file)

    # Build FFmpeg filter chain
    filters = []
    if effect == "fisheye":
        filters.append("v360=input=rect:output=ball")
    if effect == "wave":
        filters.append(f"wave=h={value}:v={value}")
    if effect == "hue":
        filters.append(f"hue=h={value}")
    if effect == "speed":
        speed = float(value)
        filters.append(f"setpts=PTS/{speed}")
    if effect == "caption":
        filters.append(f"drawtext=text='{value}':fontcolor=white:fontsize=48:x=(w-text_w)/2:y=(h-text_h)-10")

    filter_chain = ",".join(filters)

    # FFmpeg command
    cmd = [
        "ffmpeg", "-y", "-i", input_file,
        "-vf", filter_chain,
        "-preset", "fast", output_file
    ]

    subprocess.run(cmd)

    await ctx.send(file=discord.File(output_file))
