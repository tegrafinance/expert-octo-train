# MiMo Orbit 100T — Application Draft

Use this as the answers when filling out the form at <https://100t.xiaomimimo.com/>.
The reviewer scores you on **AI tools used**, **underlying model**, **project
description**, and **proof materials**. Be concrete in every field.

---

## Project name

**OrbitMind — Multi-Agent Codebase Intelligence Platform**

## One-line pitch

Autonomous multi-agent system that ingests entire repositories into MiMo-V2.5-Pro's
1M-token context window and produces architecture maps, security audits, and
ready-to-apply refactor patches.

## AI tools used (be specific)

- **Claude Code** — primary IDE harness, configured with `OPENAI_BASE_URL` set
  to the MiMo platform endpoint so MiMo-V2.5-Pro replaces Claude as the backend.
- **Cursor** — secondary harness for in-editor agentic edits, also pointed at
  the MiMo OpenAI-compatible endpoint.
- **OpenClaw** — used for parallel agent runs and benchmark sweeps.
- **MiMo Studio** (`aistudio.xiaomimimo.com`) — interactive prototyping of agent
  prompts before they are baked into `orbitmind/agents.py`.

## Underlying models

- **MiMo-V2.5-Pro** — primary brain for the four agents (Cartographer, Auditor,
  Refactorer, Reporter). Chosen for the 1M context window and agentic
  performance comparable to Claude Opus 4.6.
- **MiMo-V2.5** (omni-modal) — used for the upcoming multimodal pass that
  reviews architecture screenshots and rendered diagrams.

## Project description (long form)

OrbitMind is an open-source platform that turns a repository into a structured
intelligence report without any RAG plumbing. Instead of chunking and
embedding, it streams the full repo into MiMo-V2.5-Pro's 1M-token window and
runs a deterministic agent graph:

1. **Cartographer** — reads the manifest, top-level files, and entry points,
   then emits a JSON architecture map (modules, public APIs, dependency edges,
   hotspots by churn × complexity).
2. **Auditor** — given the map, it surfaces security, performance, and
   correctness issues with file:line citations and severity scores.
3. **Refactorer** — picks the top-N issues and emits unified-diff patches that
   apply cleanly via `git apply`.
4. **Reporter** — synthesizes everything into an HTML report with collapsible
   sections, copy-paste patch blocks, and a CI-ready Markdown summary.

Token consumption profile: a single run on a ~50k LOC repository consumes
~3–8M input tokens and ~200–500k output tokens, scaling linearly with repo
size. A typical user runs OrbitMind on every PR, which justifies a Max-tier
Token Plan.

## Proof materials

- **Public repo**: <github.com/tegrafinance/expert-octo-train>
- **Demo video** (record before submitting): 90-second screen capture of
  `orbitmind ./some-real-repo` producing a report.
- **Sample report**: include a generated `report.html` from a well-known OSS
  repo so reviewers can click through.
- **Architecture diagram**: the Mermaid block in `README.md`.
- **Token usage screenshot**: from the MiMo platform dashboard after a real run.

## Why MiMo specifically (don't skip this — it raises tier)

Three concrete reasons, not generic praise:

1. The 1M context window eliminates the RAG layer that would otherwise be the
   biggest source of bugs in a codebase agent.
2. MiMo-V2.5-Pro's MoE + MTP architecture keeps multi-agent loops cheap enough
   to run on every PR rather than on demand.
3. The OpenAI-compatible endpoint lets OrbitMind plug into Claude Code, Cursor,
   and OpenClaw without forking those tools.

## Expected monthly token consumption

- ~50 PR-triggered runs × 5M tokens average = **250M tokens / month**
- Plus development & evaluation runs: **~400M tokens / month** total
- Justifies: **Max Plan (1.6B credits)** with headroom for growth.

## Contact

Replace with your email used for MiMo platform registration. Make sure that
email is the one bound to your Xiaomi ID (FAQ #04 on the campaign page).
