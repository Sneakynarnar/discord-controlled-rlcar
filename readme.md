# discord-controlled-rlcar

> **Old project** — built for fun, may use outdated library versions.

A Discord bot that lets people control your Rocket League car via Discord messages. Uses [AutoHotKey](https://www.autohotkey.com/) to send keyboard inputs to the game window.

## How it works

The bot listens to a specific Discord channel. When someone sends a command (e.g. `forward`, `flip left`), it presses the corresponding key(s) in Rocket League via AHK.

## Setup

1. Install [AutoHotKey](https://www.autohotkey.com/)
2. Install dependencies: `pip install discord.py python-dotenv ahk`
3. Copy `.env.example` to `.env` and fill in your values:
   ```
   DISCORD_TOKEN=your_token_here
   CHANNEL_ID=your_channel_id_here
   ```
4. Run `python main.py`

## Available commands

`jump`, `forward`, `back`, `left`, `right`, `flip forward`, `flip back`, `flip left`, `flip right`, `flip forwardleft`, `flip forwardright`, `flip backleft`, `flip backright`
