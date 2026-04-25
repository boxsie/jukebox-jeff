#!/usr/bin/env python3

import os
import sys
import asyncio
import logging
import logging.handlers

from bot.client import BotClient
from cogs.jukebox import Jukebox
from discord import Intents


async def main():
    logger = logging.getLogger('discord')
    logger.setLevel(logging.INFO)

    handler = logging.handlers.RotatingFileHandler(
        filename='discord.log',
        encoding='utf-8',
        maxBytes=32 * 1024 * 1024,
        backupCount=5,
    )
    formatter = logging.Formatter(
        '[{asctime}] [{levelname:<8}] {name}: {message}',
        '%Y-%m-%d %H:%M:%S',
        style='{',
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.addHandler(logging.StreamHandler())

    discord_token = os.environ.get('DISCORD_TOKEN')
    if not discord_token:
        logger.error("Missing required environment variable: DISCORD_TOKEN")
        sys.exit(1)

    bot = BotClient(intents=Intents.all())

    async with bot:
        await bot.add_cog(Jukebox(bot=bot))
        await bot.start(discord_token)


if __name__ == "__main__":
    asyncio.run(main())
