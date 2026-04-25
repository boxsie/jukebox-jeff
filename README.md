# jukebox-jeff

A minimal Discord music bot that streams audio from YouTube into a voice channel.

## Commands

- `!oi` — summon the bot to your current voice channel
- `!stream <youtube-url>` — play audio from YouTube
- `!stop` — stop playback
- `!now` — show what's currently playing
- `!download <youtube-url>` — DM the audio file

## Requirements

- Python 3.8+
- `ffmpeg` on PATH
- A Discord bot token

## Local development

```sh
cp .env.example .env
# fill in DISCORD_TOKEN
pip install -r requirements.txt
python run.py
```

## Docker

```sh
docker build -t jukebox-jeff .
docker run --rm --env-file .env jukebox-jeff
```

## Deployment

Kubernetes manifests + 1Password-backed secrets live in the homelab repo, not here. See `serves/jukebox-jeff/` for the deploy script and manifests.

## License

MIT — see [LICENSE](LICENSE).
