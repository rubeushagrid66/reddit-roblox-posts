# Reddit Roblox Posts — Claude to Muse handoff

Workflow repo for posting Naimy's Roblox games (Cop Simulator: City Patrol and Santa Gift Rush, by Enzi Studio) on Reddit.

- **Claude** writes the article and thumbnail for each subreddit, following that folder's `RULES.md`, and commits it under `<subreddit>/submissions/<yyyy-mm-dd>-<game>-<slug>/` with `submission.json` status `ready`.
- **Muse** (the posting agent, Reddit account u/naimyz) checks the queue, verifies the game link is publicly playable, gets Naimy's approval on the exact final post, posts it, and records the result in `STATUS.md` / `status.json`.
- **Naimy** approves each exact post before it goes live.

Start here: `CLAUDE_BRIEF.md`. Current queue and posting history: `STATUS.md`.

Subreddit folders: r-roblox, r-robloxgamedev, r-RobloxDevelopers, r-ROBLOXStudio, r-SoloDevelopment, r-IndieDev, r-gamedev, r-indiegames, r-IndieGaming, r-playmygame.

Rules were checked on 2026-12-16. Each `RULES.md` links the authoritative Reddit rules page; re-check before posting.
