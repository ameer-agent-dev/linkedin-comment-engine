# linkedin-comment-engine

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Standard-agentskills.io-06B6D4.svg)](https://agentskills.io)
[![Pure Prompt | Gemini Chat Ready](https://img.shields.io/badge/Mode-Pure%20Prompt%20%7C%20Gemini%20Chat%20Ready-10B981.svg)](SKILL.md)
[![skills.sh](https://img.shields.io/badge/skills.sh-linkedin--comment--engine-111827.svg)](https://skills.sh/ameer-agent-dev/linkedin-comment-engine/linkedin-comment-engine)

An open, zero-script [Agent Skill](https://agentskills.io) (`v2.1.0`) triggered by `c:` that drafts **6 proof-of-reading LinkedIn comments** routed by post type (`celebratory`, `opinion`, `question`, `story`) across Gemini Chat, Claude, ChatGPT, Codex, Gemini CLI, OpenCode, and other [skills.sh](https://skills.sh) clients.

## Why This Skill Exists

AI-generated comments stand out immediately because they open with `"Great post!"`, leak archetype labels (`1. Light humor:`), invent fake personal stories, or exceed celebratory word limits. `linkedin-comment-engine` binds every reply to concrete anchors in the pasted post and enforces all formatting, length, and anti-cliche rules through a mandatory pre-output self-audit gate.

## One-Command Install

```bash
npx skills add ameer-agent-dev/linkedin-comment-engine
```

Manual install paths (copy the repository folder into your client's skills directory, or upload the folder in Gemini Chat):

- **Claude Code**: `~/.claude/skills/linkedin-comment-engine`
- **Codex**: `~/.codex/skills/linkedin-comment-engine`
- **Gemini CLI**: `~/.gemini/skills/linkedin-comment-engine`
- **OpenCode**: `~/.config/opencode/skills/linkedin-comment-engine`

## 30-Second First-Run Onboarding (Works for Any Niche)

This skill ships with zero hardcoded personal data. On your first run, if `references/user_profile.md` still contains `{{...}}` placeholders, your agent asks 3 quick questions once and saves your answers locally:

1. What is your role and professional background (so comments match your natural peer voice)?
2. Who is your main LinkedIn audience?
3. Any extra words, cliches, or topics you want permanently banned (or reply `"use defaults"`)?

## Trigger Phrases & When Not to Use

**Trigger phrases:**

- `"c:"` followed by a pasted LinkedIn post
- `"Use linkedin-comment-engine on this post"`
- `"Give me 6 human LinkedIn comments"`

**When Not to Use:**

- Do not use for writing original LinkedIn posts or drafting outbound DMs.
- Do not use without a pasted post, or for scraping LinkedIn behind login or auto-posting comments.

## What's Inside

```text
linkedin-comment-engine/
├── SKILL.md
├── LICENSE
├── .gitignore
├── README.md
└── references/
    ├── comment_banned_phrases.md
    ├── post_type_routing.md
    └── user_profile.md
```

**Zero-Script Rigor (Gemini Chat Compatible):** Every draft passes a Mandatory Pre-Output Self-Audit Gate checking the exact `1.` to `6.` plain-text shape, post-specificity, celebratory `<= 12` word cap (aiming for 8 to 11 words), `<= 1` first-person comment limit, banned phrases/stems, zero prose dashes, and lowercase tool casing without requiring executable scripts.

## Synthetic Walkthrough

*Synthetic example (invented post for format illustration):*

**Input:**

```text
c: Most teams think their AI agent fails because the model is weak. In reality, 80% of production breaks we audited this quarter came from missing retry limits and silent webhook timeouts. Fix your plumbing before swapping models.
```

**Validated Output:**

```text
1. Swapping models to fix a silent webhook timeout is basically changing tires because the fuel tank is empty.
2. Missing retry limits cause plenty of fires, though bad prompt boundaries still trigger plenty of silent loops in production.
3. On those 80% of breaks you audited, did dead letter queues catch them or did users report the missing runs first?
4. Adding idempotency keys right beside retry limits stops duplicate writes when a slow webhook finally responds late.
5. In a self-hosted n8n stack, explicit retry caps usually surface a silent webhook break sooner than a model swap would.
6. Calling out silent webhook timeouts instead of blaming model quality hits the real bottleneck most teams ignore.
```

## Part of the Open-Source LinkedIn Agent Skills Suite

| # | Skill | Role in Workflow | Install |
| :--- | :--- | :--- | :--- |
| 1 | [linkedin-niche-radar](https://github.com/ameer-agent-dev/linkedin-niche-radar) | 48-hour niche research & 3-style hook mining | `npx skills add ameer-agent-dev/linkedin-niche-radar` |
| 2 | [linkedin-post-engine](https://github.com/ameer-agent-dev/linkedin-post-engine) | Humanized posts, First Comments & visual specs | `npx skills add ameer-agent-dev/linkedin-post-engine` |
| 3 | [linkedin-comment-engine](https://github.com/ameer-agent-dev/linkedin-comment-engine) | 6 proof-of-reading comments routed by post type | `npx skills add ameer-agent-dev/linkedin-comment-engine` |
| 4 | [linkedin-visual-studio](https://github.com/ameer-agent-dev/linkedin-visual-studio) | HTML/SVG carousels, vector/metric cards & Thumbnails | `npx skills add ameer-agent-dev/linkedin-visual-studio` |
| 5 | [linkedin-github-storyteller](https://github.com/ameer-agent-dev/linkedin-github-storyteller) | Commit-verified build-in-public LinkedIn posts | `npx skills add ameer-agent-dev/linkedin-github-storyteller` |
| 6 | [linkedin-dm-dossier](https://github.com/ameer-agent-dev/linkedin-dm-dossier) | 30-second ICP lead dossier & 3 warm DMs under 45 words | `npx skills add ameer-agent-dev/linkedin-dm-dossier` |
| 7 | [linkedin-analytics-loop](https://github.com/ameer-agent-dev/linkedin-analytics-loop) | Dwell-time/save analytics & append-block voice patches | `npx skills add ameer-agent-dev/linkedin-analytics-loop` |

## Maintainer & License

Built and open-sourced by [Ameer Hamza](https://github.com/ameer-agent-dev) (AI Automation and Agentic AI Builder) under the [MIT License](LICENSE).
