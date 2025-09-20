import os
import json
import logging
import discord
import requests
from typing import Optional
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()

DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
FIREWORK_API_KEY = os.getenv('FIREWORK_API_KEY')
FIREWORK_API_URL = "https://api.fireworks.ai/inference/v1/chat/completions"
FIREWORK_MODEL_NAME = "accounts/sentientfoundation/models/dobby-unhinged-llama-3-3-70b-new"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


bot = commands.Bot(command_prefix='/', intents=intents)


def request_firework(topic: str) -> Optional[str]:
    """
    Request hashtag suggestions from Firework AI API.

    Args:
        topic: The topic to generate hashtags for

    Returns:
        Generated hashtags as string, or None if error occurred
    """
    if not FIREWORK_API_KEY:
        logger.error("FIREWORK_API_KEY not found in environment variables")
        return None

    payload = {
        "model": FIREWORK_MODEL_NAME,
        "max_tokens": 16384,
        "top_p": 1,
        "top_k": 40,
        "presence_penalty": 0,
        "frequency_penalty": 0,
        "temperature": 0.6,
        "messages": [
            {
                "role": "user",
                "content": f"Suggest 10 hashtags for {topic}. Divide them into global, local, niche if possible."
            }
        ]
    }

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {FIREWORK_API_KEY}"
    }

    try:
        logger.info(f"Requesting hashtags for topic: {topic}")
        response = requests.post(
            FIREWORK_API_URL,
            headers=headers,
            data=json.dumps(payload),
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            answer = data.get('choices', [{}])[0].get('message', {}).get(
                'content', 'Unable to get response from AI')
            return answer
        else:
            logger.error(
                f"API request failed with status {response.status_code}: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        logger.error(f"Request failed: {e}")
        return None
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON response: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return None


@bot.event
async def on_ready():
    """Event triggered when bot is ready."""
    logger.info(f'{bot.user} has connected to Discord!')
    print(f'{bot.user} is ready!')


@bot.command(name='hashtags')
async def hashtags(ctx, *, topic: str):
    """
    Generate hashtag suggestions for a given topic.

    Usage: /hashtags <topic>
    Example: /hashtags photography
    """
    if not topic.strip():
        await ctx.send("❌ Please provide a topic for hashtag generation.")
        return

    async with ctx.typing():
        try:
            logger.info(f"User {ctx.author} requested hashtags for: {topic}")
            response = request_firework(topic)

            if response:
                await ctx.send(f"**Hashtags for '{topic}':**\n\n{response}")
            else:
                await ctx.send("❌ Sorry, I couldn't generate hashtags at the moment. Please try again later.")

        except Exception as e:
            logger.error(f"Error in hashtags command: {e}")
            await ctx.send("❌ An error occurred while generating hashtags. Please try again later.")


@bot.event
async def on_command_error(ctx, error):
    """Handle command errors."""
    if isinstance(error, commands.CommandNotFound):
        return
    elif isinstance(error, commands.MissingRequiredArgument):                                                   
        await ctx.send("❌ Missing required argument. Use `/hashtags <topic>`")
    else:
        logger.error(f"Command error: {error}")
        await ctx.send("❌ An unexpected error occurred.")


logger.info("Starting Discord bot...")
bot.run(DISCORD_TOKEN)
