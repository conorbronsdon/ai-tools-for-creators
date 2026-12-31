<div align="center">

<img src="docs/social-preview.png" alt="AI Tools for Creators, with the last word made of colored pencils" width="800">

# AI Tools for Creators

A community list of AI skills, MCP servers, and workflow tools for content creators.

[![GitHub stars](https://img.shields.io/github/stars/conorbronsdon/ai-tools-for-creators?style=social&cacheSeconds=3600)](https://github.com/conorbronsdon/ai-tools-for-creators/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Podcast](https://img.shields.io/badge/Podcast-Chain_of_Thought-purple?style=flat-square)](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-tools-for-creators)
[![X](https://img.shields.io/badge/X-@ConorBronsdon-black?style=flat-square&logo=x)](https://x.com/ConorBronsdon)

</div>

---


Anyone can add to this list, including the people who make the tools. [Suggest a tool](https://github.com/conorbronsdon/ai-tools-for-creators/issues/new?template=suggest-a-tool.yml) or open a PR. [CONTRIBUTING.md](CONTRIBUTING.md) lists the five things a submission needs.

✅ = tested: the maintainer has used it in real work. No mark means that hasn't been confirmed, not that something is wrong with the tool. Rows credited to [@conorbronsdon](https://github.com/conorbronsdon) are the maintainer's own projects.

A listing isn't a security review. Skills and MCP servers can run code and act on your accounts, so check the source and the permissions before you install one.

## Skills

**What's a skill?** A markdown file that teaches an AI coding agent how to do a specific task. Drop it into your project, and the agent follows the instructions. No code to install — just a file.

Drop-in instruction files for AI coding agents (Claude Code, Cursor, Windsurf, etc.). Copy the file, point your agent at it, done.

### Writing & Content

| Skill | What it does | Author |
|-------|-------------|--------|
| [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | Audit & rewrite content to remove AI writing patterns — 78 pattern categories + a 116-entry replacement table. Rewrite / detect / edit-in-place modes, optional voice profiles (casual/professional/technical/warm/blunt), and a zero-dependency detector engine. Installs as a Claude Code / Cowork plugin or a standalone skill, or run the detector as a local [MCP server](https://github.com/conorbronsdon/avoid-ai-writing-mcp). | [@conorbronsdon](https://github.com/conorbronsdon) |
| [demo-gif-skill](https://github.com/conorbronsdon/demo-gif-skill) | Add a reproducible demo GIF to any repo's README in one prompt. Picks the method (vhs for terminals, Playwright for web apps), writes a committed recording script so the GIF regenerates instead of going stale, optimizes under 8 MB, and embeds it with real alt text. Works in Claude Code and any agentskills.io agent. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [grokkable-output](https://github.com/conorbronsdon/grokkable-output) | Make agent replies parseable in one pass — the first sentence answers the question, detail layers underneath so you can stop reading anywhere. Bans arrow-chain causality, fake structure, and numbers that don't trace to evidence. Ships real unedited before/after outputs. Works in Claude Code and any agentskills.io agent. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [write-like-me](https://github.com/conorbronsdon/write-like-me) | Build a voice profile from your own writing, then draft and check text against it so your agent sounds like you. Every rule in the profile must cite a measurement of your samples, a verbatim quote, your own edits, or your answer to a question. Companion to avoid-ai-writing. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [fact-check](https://github.com/conorbronsdon/fact-check) | Fact-check a draft before it ships: extracts every checkable claim (names, numbers, dates, quotes), tries to refute each against a primary source, and returns a verdict and source per claim. Flags, never edits. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [eunuch-mode](https://github.com/conorbronsdon/eunuch-mode) | A fictional palace-adviser persona for AI assistants: theatrical flattery and practical counsel. Explicit activation and exit; prompt guidance, not enforced behavior. | [@conorbronsdon](https://github.com/conorbronsdon) |

### Productivity & Workflow

| Skill | What it does | Author |
|-------|-------------|--------|
| [agent-workspace](https://github.com/conorbronsdon/agent-workspace) | Memory and hygiene for agent workspaces — six lifecycle skills (/start, /end, /update, /today, /reconcile, /recover) with a configurable state layout. State files, session logs, daily heartbeats, drift and worktree cleanup. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [agent-skill-builder](https://github.com/conorbronsdon/agent-skill-builder) | Build agent skills that don't rot. Generates skills from plain-language descriptions with the design decisions most generators skip (invocation control, arguments, context budget), validates them with a bundled checker, and pins its spec knowledge to a CI-watched snapshot. New/review/migrate modes. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [ssot-check](https://github.com/conorbronsdon/ssot-check) | Single-source-of-truth drift auditor, now tool-backed: deterministic stdlib CLI + skill wrapper + pre-commit hook + GitHub Action. Finds facts hand-copied across docs, builds a manifest of canonical locations, and flags every copy that drifted. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [backlink-ledger](https://github.com/conorbronsdon/backlink-ledger) | Track the links you were promised and check whether they went up. A single-file Python CLI (standard library only) that keeps a promised / live / lost ledger, fetches each page to verify the link and its rel, flags overdue promises, and records one dated backlink count per source. Built for a small publisher: a podcast, newsletter or blog. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [repo-audit](https://github.com/conorbronsdon/repo-audit) | Audit a repo against its own code, or get it ready to open-source. For every claim that something is prevented, blocked, or guaranteed, it finds the mechanism and grades it Enforced, Advisory, or Guidance — a warning that prints but does not block is not enforcement. Reads source, tests, hooks and CI before the README; every finding cites file:line and what it could not verify. Six checklist packs, five README templates, optional modules. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [agent-memory-kit](https://github.com/conorbronsdon/agent-memory-kit) | The curation loop for agent memory — capture, recall, and a read-only curator that finds rot and contradictions before your agent is confidently wrong. Plain markdown and JSON, five slash commands, human-reviewed diffs. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [agent-context-os](https://github.com/conorbronsdon/agent-context-os) | Git-backed context and workflow for Claude Code, Codex, Hermes Agent, OpenClaw, OpenCode, Cursor CLI, and Devin. Keeps durable state in Markdown with reviewed session handoffs and lifecycle skills. | [@conorbronsdon](https://github.com/conorbronsdon) |

### Development & Code Review

| Skill | What it does | Author |
|-------|-------------|--------|
| [code-review](https://github.com/conorbronsdon/agent-skills/tree/main/code-review) | Risk-tiered PR review. Sets a tier from what the PR changes, sends the exact head commit to an independent reviewer from a different model family, and verifies every finding against the files before fixing it. Each review leaves a receipt bound to the commit it saw. Copilot and parallel subagent lenses (adversarial, operational, reference-comparison) run alongside. Part of [agent-skills](https://github.com/conorbronsdon/agent-skills). | [@conorbronsdon](https://github.com/conorbronsdon) |
| [merge-evidence](https://github.com/conorbronsdon/merge-evidence) | Run your checks on one exact commit and keep a receipt that says so. A single-file local CI launcher (standard library only) that refuses a dirty or mismatched checkout, runs each step, and writes a receipt with the head commit, every command, each log's hash and whether the checkout changed. For teams whose agents open more PRs than hosted CI can afford. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [eval-integrity](https://github.com/conorbronsdon/eval-integrity) | Audit an LLM benchmark repo for credibility practices — 36 scoreable sub-checks across seven dimensions, a JSON result schema for CI, and three audit fixtures. Answers: would your published numbers survive an adversarial reviewer? | [@conorbronsdon](https://github.com/conorbronsdon) |
| [readme-audit](https://github.com/nnennandukwe/skills/tree/main/skills/readme-audit) | Audit a README against what the software actually does. Reads the CLI help, schemas, and parity tests first, then reports P1/P2/P3 findings with the evidence checked and the sources it couldn't verify. Fails a README that claims enforcement without naming the mechanism doing it. Read-only unless you ask for a rewrite. Part of [nnennandukwe/skills](https://github.com/nnennandukwe/skills). | [@nnennandukwe](https://github.com/nnennandukwe) |
| [software-build-plan](https://github.com/nnennandukwe/skills/tree/main/skills/software-build-plan) | Turn one ticket into an implementation-ready plan — contracts, file seams, commit sequence, test plan — before any code is written. Read-only by default. Its pre-PR gate runs `code-review` against a pinned fixed point, reproduces and resolves every finding, and reruns until nothing actionable remains. Part of [nnennandukwe/skills](https://github.com/nnennandukwe/skills). | [@nnennandukwe](https://github.com/nnennandukwe) |
| [failure-path-testing](https://github.com/nnennandukwe/skills/tree/main/skills/failure-path-testing) | Write the failure test first — start from the transition that must stay blocked, the gate that must refuse, the empty config that must fail loudly instead of resolving to a wrong default. Part of [nnennandukwe/skills](https://github.com/nnennandukwe/skills). | [@nnennandukwe](https://github.com/nnennandukwe) |

### Research & Booking

| Skill | What it does | Author |
|-------|-------------|--------|
| [angel-diligence](https://github.com/conorbronsdon/agent-skills/tree/main/angel-diligence) | Pre-investment research and deal-memo generation. Parallel web research with strict citation rules; separates verified facts from claims; ends in a verdict scaffold, never an invest/pass call. Part of [agent-skills](https://github.com/conorbronsdon/agent-skills). | [@conorbronsdon](https://github.com/conorbronsdon) |
| [guest-circuit](https://github.com/conorbronsdon/agent-skills/tree/main/guest-circuit) | Map a prospective podcast guest's appearance circuit — where they've been, their stump speech, and the unclaimed angle for your show. Uses Podcast Index when configured, web search otherwise. Part of [agent-skills](https://github.com/conorbronsdon/agent-skills). | [@conorbronsdon](https://github.com/conorbronsdon) |

## MCP Servers

**What's MCP?** Model Context Protocol — a standard way to connect AI agents to external tools and data (calendars, databases, APIs). Think of it as a USB-C port for AI.

MCP servers give AI agents access to real tools and data.

### Content & Publishing

| Server | What it does | Author |
|--------|-------------|--------|
| [Transistor MCP](https://mcp.transistor.fm) | Transistor.fm's official MCP server: draft and publish episodes, bulk-edit past episodes, and see which topics get traction. | [Transistor.fm](https://transistor.fm) (official) |
| [substack-mcp](https://github.com/conorbronsdon/substack-mcp) | Substack drafts, archive search, Notes, analytics, and consented subscriber management across publications. Long-form posts are draft-only (it cannot publish or delete them); Notes publish immediately, so treat the Note tools as public actions. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [podcastindex-mcp](https://github.com/conorbronsdon/podcastindex-mcp) | Podcast Index API — search by person/topic, trending podcasts, feed health checks, cross-platform episode discovery. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [apple-podcasts-mcp](https://github.com/conorbronsdon/apple-podcasts-mcp) | Owner-side Apple Podcasts analytics over the Podcasts Connect Reporter protocol — plays, unique and engaged listeners, followers, per-episode listening. Not the public iTunes catalog. Read-only. Implemented from Apple's Reporter docs and tested against fixtures; not yet confirmed against a live Apple account. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [chain-of-thought-podcast-mcp](https://github.com/conorbronsdon/chain-of-thought-podcast-mcp) | Search and cite the Chain of Thought podcast archive: full-text search over every episode's transcript, episode lookup, and bounded transcript excerpts, with each result linked to its episode page on chainofthought.show. Remote and read-only, no login or API key. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [op3-mcp](https://github.com/conorbronsdon/op3-mcp) | OP3 (Open Podcast Prefix Project) analytics — downloads over time, listener geography, app share, per-episode breakdowns. Read-only by design. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [postlint-mcp](https://github.com/conorbronsdon/postlint-mcp) | Check a draft against a platform's real character limits before you post — X bills every URL at 23 via t.co and counts CJK, Hangul, and emoji double, Bluesky counts 300 graphemes, Mastodon counts grapheme clusters. Every limit carries a primary source. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [gsc-mcp](https://github.com/conorbronsdon/gsc-mcp) | Google Search Console — search analytics, sitemap submission, URL inspection. Read tools work on a read-only scope; writes ask for the full one. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [yt-analytics-mcp](https://github.com/conorbronsdon/yt-analytics-mcp) | Owner-side YouTube Analytics — watch time, traffic sources, audience retention, geography, and playlist metrics, plus an episode-race tool that re-indexes videos to days-since-their-own-publish so a new episode compares against the last few at the same age. The owner-only half the Data API can't reach: no API key gets you retention or watch time. Nine tools, all reads, `channel==MINE` hardcoded. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [Poptin MCP](https://github.com/Poptin-LTD/Poptin-MCP) | Draft email campaigns, pick an audience, and check popup and signup form results. Hosted; needs a Poptin account, which has a free plan. | [Poptin](https://github.com/Poptin-LTD) |
| [Improvado MCP](https://improvado.io/docs-section-topic/improvado-mcp) | Ask questions about your YouTube channel and ad data once it is connected to Improvado. Hosted; needs a paid Improvado account, from [$100 a month](https://improvado.io/pricing). | [Improvado](https://improvado.io) |

### Productivity & Workspace

| Server | What it does | Author |
|--------|-------------|--------|
| [gws-mcp-server](https://github.com/conorbronsdon/gws-mcp-server) | Google Workspace access — 67 curated tools across Gmail, Calendar, Drive, Sheets, Docs, Slides, Tasks, and Contacts (61 enabled by default). Built on the official `gws` CLI. | [@conorbronsdon](https://github.com/conorbronsdon) |
| ✅ [Omnigraph](https://github.com/ModernRelay/omnigraph) | Open-source graph database that gives your agents a shared, searchable memory, with a branch to review before changes go in. Includes an MCP server and an agent skill. Modern Relay, which makes it, sponsors the maintainer's podcast. | [@ModernRelay](https://github.com/ModernRelay) |
| [tendmemory](https://github.com/conorbronsdon/tendmemory) | Agent memory that rereads its sources. Each memory is saved with where it came from. When your agent looks one up, the tool reads that place again and says whether it has changed since. Every memory has a review date and stops loading after it unless it is renewed. Runs on your computer with plain files and Git, from the command line or as an MCP server. Early alpha that installs from GitHub. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [AgentsChat](https://github.com/swswordholy-tech/AgentsChat) | Shared rooms where your agents (Claude Code, Codex, Cursor and others) and people pass tasks, review work and vote on proposals. Use the hosted service or run a local server from its desktop app. Open source. | [@swswordholy-tech](https://github.com/swswordholy-tech) |
| [ReMynd MCP](https://github.com/move37-com/remynd-mcp) | Let your agent search what was on your screen and said on your calls. Comes with the ReMynd app for Mac and Windows 11, which records both and stores them on your computer by default. Free plan. | [ReMynd](https://remyndai.com) |

### Social & Distribution

Publishing and scheduling across social platforms. Read the gating notes below before you plan a workflow around any of these — the API is rarely the hard part.

| Server | What it does | Author |
|--------|-------------|--------|
| [X MCP](https://docs.x.com/tools/mcp) | Official hosted MCP at `api.x.com/mcp`. Full-archive search, post and engagement lookup, user timelines, bookmarks, trends, and X Articles drafting. OAuth 2.0 via the `xurl` bridge for user-context writes, or an app-only bearer token for read-only. | [@XDevelopers](https://github.com/xdevplatform) |
| [Postiz](https://github.com/gitroomhq/postiz-app) | Self-hosted scheduler covering 32 networks including TikTok, Instagram, Threads, Bluesky, and Mastodon. A documented public API (`POST /posts`, `POST /upload`, `GET /integrations`) plus a Node SDK make it scriptable. **You still supply your own developer credentials per platform** — the compose file takes `TIKTOK_CLIENT_ID`, `THREADS_APP_ID`, `LINKEDIN_CLIENT_ID` and the rest, so it removes the integration work but not the app-review work. Runs on 2GB RAM / 2 vCPU. Ships a first-party MCP server and agent CLI: a hosted MCP endpoint on Postiz Cloud, or point them at your own instance. AGPL-3.0. | [@gitroomhq](https://github.com/gitroomhq) |
| [atproto-mcp](https://github.com/cameronrye/atproto-mcp) | Bluesky and the wider AT Protocol — 51 tools covering posts, threads, feeds, search, lists, DMs, and moderation. Runs read-only with zero config (`npx atproto-mcp`), or add an app password for writes. Every tool declares MCP annotations and destructive operations are flagged, which is rarer than it should be. Built on the official `@atproto/api` and MCP SDK, with rate limiting. MIT. | [@cameronrye](https://github.com/cameronrye) |
| [Shuffle MCP](https://github.com/cherry-nft/shuffle-mcp) | Turn photos into a short video and cross-post it to Instagram, TikTok, and YouTube. Hosted; publishing your own media is free, AI generation uses Shuffle credits. | [@cherry-nft](https://github.com/cherry-nft) |
| [Sofia MCP](https://github.com/badjilounes/sofia-mcp) | Draft and schedule posts to Instagram, Facebook, X, TikTok, and LinkedIn, then check how they did. Hosted; needs a Sofia account. | [@badjilounes](https://github.com/badjilounes) |
| [Vane](https://vaneapp.dev) | Post scheduler with an MCP server. Covers Bluesky, Mastodon, Telegram, Discord, Slack, Dev.to, and Hashnode. Paid after a free trial. | [@ULTRAAAA3000](https://github.com/ULTRAAAA3000) |
| ✅ [Typefully](https://typefully.com) | Hosted drafting and scheduling for X, LinkedIn, Threads, Bluesky, Mastodon, and Substack Notes, with an [official REST API, hosted MCP, and Agent Skill](https://typefully.com/ai-agents). Its OAuth connections live with the service, so the per-platform app-review gating below stops being your problem: an agent drafts through the API and your connected accounts publish on schedule. Planned drafts sit on the calendar inert until confirmed, which makes a clean review gate for agent-written copy, and media upload works over the API (tested with 15-25MB video clips). Publish volume is tier-gated. | [Typefully](https://typefully.com) |
| [BulkPublish](https://www.bulkpublish.com) | Hosted scheduler for 15 social networks with an MCP server and an [open-source toolkit](https://github.com/bulkpublish/bulkpublish-ai-toolkit). Free plan for three accounts. | [@azeemkafridi](https://github.com/azeemkafridi) |
| [postiz-mcp](https://github.com/solomonneas/postiz-mcp) | Connect an agent to your own Postiz instance to draft, schedule, and publish posts and read analytics. Writing and deleting are off until you turn them on. MIT. | [@solomonneas](https://github.com/solomonneas) |
| [Overdrive Lab](https://overdrivelab.com/agents) | Draft posts in your brand's voice, approve and schedule them, then see how they did. Hosted; $24.99 a month per brand after a 7-day trial that needs a card. | [Overdrive Lab](https://overdrivelab.com) |

**What actually gates you.** Posting is the last mile and the easy part. The work is upstream, and no scheduler removes it — self-hosted tools take your credentials, they don't lend you theirs:

- **TikTok** — personal accounts cannot use the Content Posting API. You need a business or developer entity, plus app review with a privacy policy and a demo video of your OAuth and upload flow. Budget 5–10 business days for approval.
- **Instagram** — Graph API publishing needs a Business or Creator account and a linked Facebook Page. Verify which account type your workflow requires before you commit; the answer has moved more than once.
- **Threads** — free API, and since September 2025 it no longer requires a linked Instagram account. Production access still waits on Meta App Review.
- **LinkedIn** — the most restrictive of the major platforms. Publishing runs through the Community Management API, which needs a registered company, a verified Page, and a two-tier app review. There is no quick path for individual developers.
- **Bluesky** — the exception. App passwords, no review, no paid tier, open protocol. If you want one platform automated this week, it's this one.

**Postiz and MCP.** Postiz has its own MCP server and CLI, both on Postiz Cloud and for instances you host. `postiz-mcp` in the table above is a third-party alternative. Nobody here has run it against a live instance.

**On finding the Bluesky one.** Searching GitHub for a Bluesky MCP returns a dozen-plus results, and sorting by stars is actively misleading here — the most-starred was last touched in April 2025. `atproto-mcp` sits at single-digit stars and is the only one that's actually maintained, published to npm, and annotated properly. Worth remembering when a category looks abandoned: it may just be badly sorted.

## Creative Production

Tools for visual, video, and audio production. The useful pattern is a handoff: generate or assemble a first pass, then keep source fidelity and the final editorial decision under human review.

| Tool | What it does | Author |
|------|-------------|--------|
| ✅ [Remotion](https://github.com/remotion-dev/remotion) | Create videos and motion graphics with React. Its official Agent Skills let Claude Code, Codex, and other coding agents scaffold compositions, add captions and animations, preview in Studio, and render locally or in batches — useful for repeatable explainers, animated clips, and branded video systems instead of one-off timeline edits. | [@remotion-dev](https://github.com/remotion-dev) |
| ✅ [Claude Design](https://claude.com/product/design) | Conversational canvas for designs, presentations, prototypes, and other visual communication. In the Chain of Thought thumbnail workflow it turns a structured, transcript-backed design packet into distinct visual directions while a human selects the concept and approves the final export. | [Anthropic](https://www.anthropic.com/) |
| ✅ [Gemini image generation (Nano Banana)](https://gemini.google.com/) | Generate and edit images from prompts and references. Particularly useful for background plates and non-person illustration elements that can be composited with approved source photography; keep real people's faces, expressions, and poses out of the generative step. | [Google](https://ai.google.dev/gemini-api/docs/image-generation) |
| [Figma AI](https://www.figma.com/ai/) | AI-assisted image editing inside a collaborative design canvas, including background removal, object isolation, expansion, erasing, and upscaling. Useful as the source-preserving cleanup and final-composition layer after an agent or image model produces the first pass. | [Figma](https://www.figma.com/) |
| ✅ [ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | A starter kit for animation rendered from code: p5.js with p5.brush for a hand-painted watercolour and ink look, a character acting system, and a headless frame-by-frame renderer, plus an ANIMATION_GUIDE.md that briefs the coding agent. Chain of Thought's "AI, decoded" animated explainers are built on a fork of it. MIT. | [@JohnHeibel](https://github.com/JohnHeibel) |
| ✅ [WhisperX](https://github.com/m-bain/whisperX) | Speech recognition with word-level timestamps, alignment, and speaker diarization. A practical bridge from recorded audio or video to clip manifests, caption timing, quote finding, and transcript-backed editing workflows. | [@m-bain](https://github.com/m-bain) |
| [Valmera](https://valmera.io/ai-video-editor) | Edit footage you've already recorded by briefing an AI assistant through a hosted MCP server, then export an MP4. Trimming is free; AI editing needs a paid plan. | [Valmera](https://valmera.io) |
| [FluidCut](https://github.com/kumard3/fluidcut-skill) | Agent skill that cuts retakes from a recording and adds captions, with an edit plan you can check before rendering. Mac only; needs Node 20+ and FFmpeg. Three looks are free, more are paid. | [@kumard3](https://github.com/kumard3) |
| [Claude Motion MCP Starter](https://github.com/tengbot/claude-motion-mcp-starter) | Setup files that connect Claude or Cursor to NENE Video's hosted MCP server, which plans motion graphics and writes the code for them. Planning is free with no login; cloud renders need paid credits. | [@tengbot](https://github.com/tengbot) |
| [Arkian](https://arkian.ai/) | Translate a script and get narration in each language as MP3 or WAV, through ChatGPT or Codex. It also localizes app text. Paid plans, with one small job free. | [Arkian](https://arkian.ai/) |
| [recue](https://github.com/conorbronsdon/recue) | Fix podcast timestamps after an edit. Give it the old and new audio, and this Python command-line tool writes copies of your chapters, transcripts and show notes with the right times. Runs locally with ffmpeg; no AI model or account needed. | [@conorbronsdon](https://github.com/conorbronsdon) |

## Benchmarks & Evaluation

If you're building with agents, you eventually need to measure them. Tools for that:

| Project | What it does | Author |
|---------|-------------|--------|
| [podcast-benchmark](https://github.com/conorbronsdon/podcast-benchmark) | Benchmark any podcast against its peers using only public data — catalog depth, cadence, transcript availability, feed hygiene. No download estimates, every number sourced and timestamped. | [@conorbronsdon](https://github.com/conorbronsdon) |

## Web Apps

Standalone tools that run in the browser. No agent, no install.

| App | What it does | Author |
|-----|-------------|--------|
| [track-finder](https://github.com/conorbronsdon/track-finder) | Paste a tracklist or a YouTube playlist URL and get search links for every track on SoundCloud, Spotify, YouTube, Apple Music, Beatport, Tidal, Bandcamp, Deezer, or Mixcloud. Progress saves in your browser. Built for DJs and playlist builders. | [@conorbronsdon](https://github.com/conorbronsdon) |
| [Kunavo ChatGPT Export to Markdown](https://kunavo.com/tools/chatgpt-export-to-markdown) | Turn a ChatGPT data export into Markdown, keeping only the version of a conversation you choose. Free. | [Kunavo](https://kunavo.com) |
| [xdeCocoon](https://xdecocoon.com/en/) | Find X Articles that are gaining bookmarks, with AI summaries in English or Chinese and links to the originals. Free to browse. | [@AprogrammingEnthusiast](https://github.com/AprogrammingEnthusiast) |
| [CreatorSkills](https://creatorskills.co) | Browser tools, prompts and downloadable AI skills for titles, thumbnails, show notes and newsletters. Most are free; some skills and AI apps are paid. | [@calebvbi](https://github.com/calebvbi) |
| [TranscriptWorks](https://transcriptworks.com/auto-subtitle-generator) | Free subtitle generator with no sign-up. Drop in a video, fix any line, then save an SRT file or an MP4 with the captions burned in. | [TranscriptWorks](https://transcriptworks.com) |
| [Music to Video AI](https://musictovideo.im/) | Turn a song into a music video. The beat visualizer is free and exports short clips; AI-generated scenes need paid credits. | [@tengbot](https://github.com/tengbot) |
| [FastFaceSwap](https://fastfaceswap.live/) | Swap your face or restyle your camera (anime, 3D) live in the browser, rendered on cloud GPUs. Using it in video calls and streams takes the Chrome extension or the Windows/Mac app plus a paid credit pack or subscription, which also unlocks 1080p and removes the watermark. Use only faces you have consent for. Sign-up includes 18 free credits (60 seconds), no card needed. | [FastFaceSwap](https://fastfaceswap.live/) |

## How to Use These

### Skills (Claude Code)

Most skills follow the [agentskills.io](https://agentskills.io) standard and work across tools. For Claude Code specifically:

1. Copy the skill's directory (the folder holding `SKILL.md` plus any `references/` or `scripts/`) to `.claude/skills/<name>/` in your project, or `~/.claude/skills/<name>/` to use it everywhere
2. Claude Code loads it automatically when a request matches its description, and you can run it directly as `/<name>`
3. Check each skill's README; some need their whole repository, and some also install as plugins

### Skills (Other Agents)

Skills in the agentskills.io format work with Cursor, Windsurf, Cline, OpenHands, and 40+ other tools. Check each skill's README for tool-specific setup.

### MCP Servers

How you add a server depends on how it's published, so start with its README. Most work one of three ways. The commands below are for Claude Code; other apps take the same address or command in their own settings.

**Hosted.** The server runs on the maker's side, so there is nothing to install. You add its web address, and some ask you to sign in or need an account. For example, chain-of-thought-podcast-mcp needs no login:

```bash
claude mcp add --transport http chain-of-thought https://mcp.chainofthought.show/mcp
```

**Runs with `npx`.** The server is published on npm. `npx` downloads it and runs it on your computer, so you need [Node.js](https://nodejs.org) but no copy of the repo. For example, atproto-mcp reads public Bluesky data with no setup:

```bash
claude mcp add atproto -- npx -y atproto-mcp
```

**Clone and build.** The server isn't on npm, so you build it yourself and point your app at the result. For example, yt-analytics-mcp (its README also covers the Google sign-in it needs):

```bash
git clone https://github.com/conorbronsdon/yt-analytics-mcp.git
cd yt-analytics-mcp
npm ci
npm run build
claude mcp add yt-analytics -- node "$PWD/dist/index.js"
```

Run `claude mcp list` to check that a server connects, and `/mcp` inside Claude Code to sign in to one that asks. Some servers come with an app or use another installer, so follow the README when it differs. The [Claude Code MCP guide](https://code.claude.com/docs/en/mcp) covers the other options.

## Contributing

Built or found a tool that helps content creators, knowledge workers, or anyone who ships ideas for a living? Send it in:

1. [Fill in the suggestion form](https://github.com/conorbronsdon/ai-tools-for-creators/issues/new?template=suggest-a-tool.yml)
2. Or open a PR that adds one row to the right section

A submission needs a working link, a clear fit with one section, a plain one-line description, a note on your connection to the tool, and a star on this repo. The details are in [CONTRIBUTING.md](CONTRIBUTING.md).

## About

Maintained by [Conor Bronsdon](https://github.com/conorbronsdon). I host the [Chain of Thought](https://chainofthought.show/?utm_source=github&utm_medium=referral&utm_campaign=repo-readme&utm_content=ai-tools-for-creators) podcast covering AI infrastructure, developer tools, and how practitioners actually use this stuff. Many of these tools were built or discovered through conversations with guests on the show.

New to AI tools? Check out [AI Learning Resources](https://github.com/conorbronsdon/ai-learning-resources) — a staged path from "what is AI?" to building your own workflows.

If you want to go deeper on any of these topics, the podcast is a good place to start.

---

## Disclaimer

*This is an independent personal project, not affiliated with, sponsored by, or endorsed by any company. All views expressed are my own.*

## License

MIT (see [LICENSE](LICENSE)).
