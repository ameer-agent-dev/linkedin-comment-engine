# Comment Banned Phrases & Direct-Paste Hygiene

## Contents

- [Hard-Banned Generic Openers and Cliches](#hard-banned-generic-openers-and-cliches)
- [Hard-Banned Pitching and Out-of-Scope Language](#hard-banned-pitching-and-out-of-scope-language)
- [Direct Copy-Paste Formatting Rules](#direct-copy-paste-formatting-rules)
- [Capitalization Rules](#capitalization-rules)
- [Emoji Rules](#emoji-rules)
- [Banned-to-Human Rewrite Examples](#banned-to-human-rewrite-examples)

## Hard-Banned Generic Openers and Cliches

Never use any of the following phrases or their inflected variants anywhere in a comment (case-insensitive, with curly apostrophes and repeated whitespace normalized; all enforced deterministically by `scripts/lint_comments.py`):

- `Great post`
- `Love this` (including `Loved this`, `Loves this`, `Loving this`)
- `So true`
- `Totally agree`
- `This resonates` (including `This resonated`)
- `Insightful`
- `Valuable`
- `Thought-provoking` (and `Thought provoking`)
- `Kudos`
- `Spot on`
- `Absolutely`
- `Transformative`
- `Thanks for sharing`
- `In today's world` (and `In today's landscape`, `In today's era`, `In today's fast-paced world`, `In today's digital world`)

Also never use hollow AI filler words, their inflected stems, AI-tell framing phrases, or empty praise wrappers (all enforced by `scripts/lint_comments.py`):

- AI filler stems and tell phrases: `delve` (`delves`, `delved`, `delving`), `leverage` (`leverages`, `leveraged`, `leveraging`), `synergy` (`synergies`, `synergistic`), `game changer` (`game-changer`, `game changers`), `unlock` (`unlocks`, `unlocked`, `unlocking`), `elevate` (`elevates`, `elevated`, `elevating`), `empower` (`empowers`, `empowered`, `empowering`), `seamless` (`seamlessly`), `robust` (`robustly`, `robustness`), `cutting edge` (`cutting-edge`), `groundbreaking`, `tapestry`, `moreover`, `furthermore`, `landscape` (`landscapes`), `crucial` (`crucially`), `whereas`, `it is worth noting` (`it's worth noting`), `as someone who`, `I am excited to share` (`I'm excited to share`), `let's dive in` (`lets dive in`).
- Empty praise wrappers: `couldn't agree more`, `well said`, `100% this`, `gold right here`, `needed to hear this today`.

## Hard-Banned Pitching and Out-of-Scope Language

Never turn a LinkedIn comment into a sales pitch, lead magnet, or self-promo drop:

- Banned pitching phrases: `DM me`, `book a call`, `check out my`, `link in bio`, `link in comments`, `hire me`, `my agency`, `we help companies`, `happy to help you build this`, `send me a message`.
- User-configured banned topics: Respect any extra banned words, cliches, or topics saved in `references/user_profile.md`.
- Do not force your own tools, products, or links into a comment when the post is about a different domain.
- Never invent first-person micro-stories or fabricated metrics; at most 1 of the 6 comments may use first-person pronouns (`I`, `I've`, `I'm`, `my`, `we`, `we've`, `our`), and only cite experiences explicitly present in the pasted post, user-supplied notes, or verified background facts saved in `references/user_profile.md`.

## Direct Copy-Paste Formatting Rules

Every comment must be ready to copy and paste straight into LinkedIn with zero cleanup:

- **Zero Markdown:** No `**bold**`, no `*italic*`, no `_italic_`, no `__underline__`, no `# headings`, no backticks, and no `[text](url)` links.
- **Zero Prose or Unicode Dashes:** Never use en dashes (U+2013), em dashes (U+2014), horizontal bars (U+2015), minus signs (U+2212), double hyphens (`--`), or spaced hyphens (` - `) as prose punctuation. Use commas, periods, or clean sentence breaks instead. Standard compound words without surrounding spaces (like `self-hosted` or `1-sentence`) are fine.
- **Zero Raw HTML Entities:** Never emit raw named or numeric HTML entity codes (ampersand-prefixed sequences ending in a semicolon).
- **Zero Archetype Labels or Prefixes:** Never prefix a comment with `Light humor:`, `[Contrarian]`, `(Question)`, `Option 1:`, or any commentary before `1.` or after `6.`.
- **Zero Duplicate Lines:** All 6 options must be distinct.
- **Hard Length Limits:** 1 to 2 sentences normally, hard ceiling of 3 sentences for `opinion`, `question`, and `story` posts; hard ceiling of 1 sentence, 12 words or fewer for `celebratory` posts.

## Capitalization Rules

- **Uppercase `AI` Always:** Write `AI` in uppercase every time. Never write `ai` or `Ai`.
- **Lowercase Standard Tech Tools (`LOWERCASE_TOOLS`):** Write standard tech tools and platforms in this unified list strictly in lowercase for a clean, plain-text peer voice:

  - `n8n`, `claude`, `gemini`, `chatgpt`, `openclaw`, `hermes`, `python`, `github`, `mcp`, `docker`, `slack`, `notion`, `cursor`, `langchain`, `make`, `zapier`, `openai`, `anthropic`, `linkedin`, `reddit`, `shopify`, `stripe`, `woocommerce`, `terraform`.

- **Third-Party Author Brands Keep Natural Casing:** Third-party author company and product names not in `LOWERCASE_TOOLS` (such as `LedgerPulse`) keep their natural brand casing.

## Emoji Rules

- **Zero Opening Emojis:** Never start a comment with an emoji.
- **Maximum One Closing Emoji:** Use at most 1 natural emoji per comment, placed only at the very end of the comment.
- **Default to Zero Emojis:** Most technical, contrarian, question, and story comments read sharper with zero emojis. Reserve a single closing emoji mainly for occasional celebratory replies.

## Banned-to-Human Rewrite Examples

| Banned / AI-Smelling Draft | Why It Fails | Clean Human Rewrite |
| :--- | :--- | :--- |
| `Great post! Totally agree that webhook timeouts are a huge issue.` | Uses 2 banned phrases and could fit any post on webhooks. | `Whenever a webhook listener runs without hard retry caps, a single silent timeout can quietly stall the whole downstream queue.` |
| `This resonates so much -- thanks for sharing such insightful thoughts!` | Uses 3 banned phrases plus a prose double hyphen. | `Calling out missing retry limits instead of blaming model quality nails the real production bottleneck.` |
| `🔥 Love this! DM me if you want help automating your invoices in n8n.` | Opening emoji, banned phrase, pitching, and forced `n8n` mention. | `Adding a simple ID length check before the sync runs stops those stripped leading zero bugs before they ever hit a client.` |
