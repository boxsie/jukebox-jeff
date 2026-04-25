import os
import discord

from discord.utils import get

FFMPEG_OPTIONS = {'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5', 'options': '-vn'}

class Voice(object):
    def __init__(self, bot):
        self.bot = bot
        self.voice = None
        self.now_playing = None


    async def join_voice_channel(self, channel):
        import asyncio
        
        if self.voice and self.voice.is_connected():
            await self.voice.move_to(channel)
        else:
            # Clean up any existing connection
            if self.voice:
                try:
                    await self.voice.disconnect()
                except:
                    pass
            
            # Retry connection with exponential backoff
            for attempt in range(3):
                try:
                    self.voice = await asyncio.wait_for(
                        channel.connect(timeout=30.0), 
                        timeout=45.0
                    )
                    break
                except asyncio.TimeoutError:
                    if attempt < 2:
                        await asyncio.sleep(2 ** attempt)  # 1s, 2s, 4s delays
                        continue
                    raise
                except Exception as e:
                    if attempt < 2:
                        await asyncio.sleep(2 ** attempt)
                        continue
                    raise


    async def play(self, channel, source, title):
        if source.startswith('http') or source.startswith('https'):
            await self._play_url(channel, source, title)
        else:
            await self._play_file(channel, source, title)

        print(f'Playing {source} in {channel.name}...')


    async def stop(self):
        self.voice.stop()
        await self._set_now_playing()


    async def _set_now_playing(self, source=None, title=None):
        if source and title:
            self.now_playing = {
                'source': source,
                'title': title
            }
            await self.bot.change_presence(activity=discord.Activity(type=discord.ActivityType.listening, name=title))
        else:
            self.now_playing = None
            await self.bot.change_presence(status=discord.Status.idle)


    async def _play_file(self, channel, file_path, title):
        await self.join_voice_channel(channel)
        await self._set_now_playing(file_path, title)
        await self._voice_play(discord.FFmpegPCMAudio(file_path), title)


    async def _play_url(self, channel, url, title):
        await self.join_voice_channel(channel)
        await self._set_now_playing(url, title)
        await self._voice_play(discord.FFmpegPCMAudio(url, **FFMPEG_OPTIONS), title)


    async def _voice_play(self, source, title):
        if self.voice.is_playing():
            self.voice.stop()

        self.voice.play(source)