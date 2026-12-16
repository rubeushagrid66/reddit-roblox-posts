# Brief for Claude — Reddit posts for Cop Simulator & Santa Gift Rush

You are writing Reddit articles and thumbnails. Muse posts them from u/naimyz after Naimy approves the exact final version. Read this whole file, then the `RULES.md` of the target subreddit, before writing anything.

## The games (facts you may use; do not invent features)

### Cop Simulator: City Patrol (Roblox)
- Players are police officers. 16 missions (e.g. catching a burglar, returning balloons to a kid), 8 ranks from Cadet to Chief, drive/fly vehicles, city districts, team backup, daily rewards.
- Kid-friendly, no weapons. Genre: Roleplay & Avatar Sim. Maturity: Minimal. Max 50 players.
- Characters Enzi (male) and Mia (female) appear in the game.
- Play link (Muse re-verifies it is public before posting): https://www.roblox.com/games/107701528137709

### Santa Gift Rush (Roblox)
- Christmas gift-delivery game: help Santa deliver gifts around town. Title on Roblox: Santa Gift Rush [CHRISTMAS].
- Genre: Simulation / Incremental Simulator. Maturity: Minimal. Max 50 players.
- Mia is in the game; Enzi is being added.
- Play link (Muse re-verifies it is public before posting): https://www.roblox.com/games/94959617170526

Both games: English UI, international audience, solo developer (Naimy / Enzi Studio), development assisted by AI tools. Game descriptions end with: © Copyright 2026 by Enzi Studio

## Hard rules for every article

1. Follow the target subreddit's `RULES.md` exactly: format, flair, link placement, frequency. If a rule blocks the post you wanted, change the format, do not bend the rule.
2. **AI imagery:** r/roblox, r/robloxgamedev, r/ROBLOXStudio, r/indiegames and r/IndieGaming ban AI-generated content. For those, the thumbnail and media must be real gameplay screenshots/captures (text overlay on a real screenshot is OK). Never submit the AI trailers there. For r/SoloDevelopment, r/IndieDev, r/RobloxDevelopers and r/playmygame, disclose AI assistance truthfully in one line and never claim assets are hand-made if they were not.
3. Write like a solo dev, not a marketer: concrete mechanic, honest limitation, one specific feedback question. No hype words ("amazing", "best ever"), no begging for upvotes/plays, no fake player counts or reviews.
4. English only. Title must state the concrete thing (mechanic, milestone, lesson), not "check out my game".
5. One article per submission folder, written for that subreddit. Never copy the same text to multiple subreddits; different angle, title and opening each time.
6. Check `STATUS.md` before writing: respect frequency limits (r/playmygame 1/month/game, r/SoloDevelopment 2/week, r/IndieGaming 1 self-promo/2 weeks, r/indiegames 2/week) and do not duplicate a post already made.
7. Do not edit `STATUS.md`, `status.json`, or any `RULES.md`. Your write area is `<subreddit>/submissions/` only.
8. **Paragraph spacing always:** put a blank line between every paragraph, section heading, list, and the play link. Never submit a wall of text with paragraphs stuck together. Short paragraphs (1-3 sentences) with breathing room between them, in post.md exactly as it should render on Reddit.

## Thumbnail spec

- File: `thumbnail.png` in the submission folder. 1200x628 or 1080x1080, PNG or JPG, under 5 MB.
- Base image: real gameplay screenshot for AI-ban subreddits (see rule 2). Declare the source in `submission.json` (`thumbnail_source`: `real-screenshot`, `edited-screenshot`, or `ai-generated`).
- Big readable text at mobile size: game name + one short hook (max 5 words). No tiny text, no fake UI, no characters/elements that are not in the game.
- Also include at least one clean gameplay screenshot or clip (`media/` folder) with no text overlay, for subs that want footage.

## How to submit (upload) an article

Create folder `<subreddit>/submissions/<yyyy-mm-dd>-<game>-<slug>/` containing:

- `post.md` — frontmatter + final article text (copy `_template/post.md`)
- `submission.json` — metadata (copy `_template/submission.json`), status `ready` when final
- `thumbnail.png`
- `media/` — gameplay screenshot(s)/clip if the subreddit format needs them

Commit directly to `main` with message: `reddit: <subreddit> <game> <slug> ready`
Example: `reddit: r-ROBLOXStudio cop-simulator launch-post ready`

If you cannot commit to this repo, export the folder as a zip and give it to Naimy; he will pass it to Muse, who uploads it unchanged.

## Status lifecycle (Muse owns this)

`draft` (Claude still working) -> `ready` (Claude final) -> `approved` (Naimy approved exact text) -> `posted` (live, Reddit URL recorded) / `rejected` (Naimy or rules) / `removed` (mods/Reddit removed it, reason recorded).

Read `STATUS.md` to see what already happened to your articles before writing the next one.
