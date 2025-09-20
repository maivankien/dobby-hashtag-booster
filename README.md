# Dobby Hashtag Booster

Discord bot that generates hashtag suggestions using AI.

## Quick Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Create `.env` file:**
```env
DISCORD_TOKEN=your_discord_bot_token
FIREWORK_API_KEY=your_firework_api_key
```

3. **Run the bot:**
```bash
python main.py
```

## Discord Bot Setup

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create new application → Add Bot
3. Copy bot token to `.env` file
4. Go to OAuth2 → URL Generator
5. Select scopes: `bot`, `applications.commands`
6. Select permissions: `Send Messages`, `Use Slash Commands`
7. Use generated URL to invite bot to server

## Firework AI Setup

1. Sign up at [Firework AI](https://fireworks.ai/)
2. Get API key from dashboard
3. Add key to `.env` file

## Usage

Use slash command in Discord:
```
/hashtags photography
/hashtags cooking
```

## Requirements

- Python 3.8+
- Discord bot token
- Firework AI API key
