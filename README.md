# Discord Community Tracker

A Community Management bot built with `discord.py`. It passively monitors a designated channel, stores messages in a volatile 24-hour memory buffer, and uses an LLM to generate a clean, structured "Daily Recap" identifying major discussions, active members, and unresolved questions.

## Features
- **Passive Monitoring:** Tracks messages without interfering in chat.
- **Privacy-First:** Implements a strict 24-hour memory cycle. Messages are held in RAM and automatically purged daily to comply with PII constraints.
- **AI Recap:** Eliminates spam (e.g., grouping 50 "gm" messages) and produces an insightful markdown summary.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a Discord Bot in the [Discord Developer Portal](https://discord.com/developers/applications) and enable the **Message Content Intent**.
4. Set your environment variables in `.env`:
   ```text
   DISCORD_TOKEN=your_bot_token
   OPENAI_API_KEY=sk-...
   TARGET_CHANNEL_ID=1234567890
   ```

## Usage
Run the bot via CLI:
```bash
python -m src.bot_listener
```
In your Discord server, an Admin can force a recap at any time using `!force_recap`.
