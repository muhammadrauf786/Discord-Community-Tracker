# Discord Community Tracker: Daily Recap Sketch

A Python sketch of a Discord daily recap bot: listen, buffer in memory, summarise, post.

Write-up with honest limits: https://muhammadrauf.com/discord-community-tracker-daily-recap/

## Honest scope first

This is a recap sketch, not a community product. The three piece shape is right. Consent, scope, and trust need building.

- Privacy door open by default: if TARGET_CHANNEL_ID is missing or zero, the bot records every channel it can see, including direct messages, and the daily task never reports.
- Deleted words stay: no edit or delete handler, so deleted messages remain in the buffer until the calendar date changes.
- Unbounded memory: no size cap, other bots are recorded, attachments and reactions are ignored, author identity is a display name, not a member id.
- Recap starts at startup: the 24 hour loop runs immediately on ready, with no community timezone or chosen hour, and ready can fire again after reconnect.
- Last 200 messages only: busy servers are summarised from the final slice with no coverage note, counting, deduplication, or message links.
- Mentions unprotected: recap chunks are sent with default mention behaviour, split by slicing at 1900 characters.
- Chat talks back: member text is interpolated into the prompt, names and content go to a third party model with no notice or opt out, and the synchronous call blocks the async bot.
- Mock and errors: the mock recap is labelled, but client construction can raise before it, and provider error text is posted to the channel.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly and nothing is backdated.
- The old README contained key shaped values in setup. They have been removed; if any was ever a real key, revoke and rotate it.

## What is in the code

- Bot listener with message handler, admin forced recap command, and 24 hour task.
- In-memory data store with date rollover reset.
- Recap module with labelled mock and model prompt.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Discord-Community-Tracker.git
cd Discord-Community-Tracker
pip install -r requirements.txt
python -m src.bot_listener
```

Configure one target channel and tell members before recording anything. Treat output as a sketch only.

## Configuration

Environment variable names referenced by the code:

- `DISCORD_TOKEN`
- `OPENAI_API_KEY`
- `TARGET_CHANNEL_ID`

No environment example or boot time validation is committed. Use placeholders only in documentation, never a real secret or key. Message Content Intent must be enabled for the bot.

## Testing

One test covers the store add, read, and clear path. Before real use, add tests for channel filtering, delete handling, reset timing, busy day chunking, missing key, provider failure, and mention safety. Pytest must be added to requirements first.

Dependencies, Discord, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Fail closed scope per server, member notice and opt out.
2. Edit and delete handling, bot exclusion, buffer cap, member ids.
3. Real counts with coverage stated in every recap.
4. Whole window chunking, cited summaries, jump links.
5. Timezone scheduling, missed run recovery, moderator channel first.
6. Mentions disabled, async model calls, budget caps, private errors.
7. Pin dependencies, add pytest, test the branches that matter.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample messages only in issues and tests, never real member data or keys.

## License

MIT, see [LICENSE](LICENSE).
