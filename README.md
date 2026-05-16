# OrbitMind

> Multi-agent codebase intelligence platform powered by **Xiaomi MiMo-V2.5-Pro**.

OrbitMind ingests an entire repository into a 1M-token context window and runs
a four-agent loop — **Cartographer → Auditor → Refactorer → Reporter** — to
produce:

1. An architecture map (modules, data flow, hotspots).
2. A security / performance / correctness audit.
3. Ready-to-apply refactor patches (unified diffs).
4. A consolidated HTML report.

Built for the [MiMo Orbit 100T Token Program](https://100t.xiaomimimo.com/).

---

## Why MiMo

| Capability               | Used for                                              |
| ------------------------ | ----------------------------------------------------- |
| MiMo-V2.5-Pro (1T MoE)   | Planning, code reasoning, patch generation            |
| 1M-token context window  | Whole-repo grounding without RAG                      |
| Hybrid attention + MTP   | Fast multi-step agent loops                           |
| MiMo-V2.5 (omni-modal)   | Architecture diagram rendering & screenshot review    |
| OpenAI-compatible API    | Drop-in backend for Claude Code / Cursor / OpenClaw   |

## Architecture

```
        ┌────────────┐
 repo → │Orchestrator│ ──► shared scratchpad ──► HTML report
        └─────┬──────┘
              │
   ┌──────────┼──────────────┬──────────────┐
   ▼          ▼              ▼              ▼
Cartographer Auditor    Refactorer       Reporter
 (map)       (issues)   (diffs)          (synthesis)
   │          │              │              │
   └──────────┴──────────────┴──────────────┘
                       MiMo API
```

Each agent is a thin wrapper over `client.chat()` with a focused system prompt
and a tool registry (`read_file`, `grep`, `list_dir`, `write_patch`).

## Quick start

```bash
# 1. install
pip install -e .

# 2. configure
cp .env.example .env
# edit .env and set MIMO_API_KEY

# 3. run on any repo
orbitmind ./path/to/repo --out report.html
```

Or use it programmatically:

```python
from orbitmind import OrbitMind

mind = OrbitMind(repo="./my-project")
report = mind.run()
report.save("report.html")
```

## Using OrbitMind as a Claude Code / Cursor backend

The MiMo platform exposes an OpenAI-compatible endpoint. Point your harness at it:

```bash
export OPENAI_BASE_URL=https://platform.xiaomimimo.com/v1
export OPENAI_API_KEY=$MIMO_API_KEY
export OPENAI_MODEL=mimo-v2.5-pro
```

OrbitMind then runs as an agent inside Cursor/Claude Code, with full repo
context.

## Roadmap

- [ ] Streaming token output per agent
- [ ] Persistent scratchpad (SQLite)
- [ ] PR creation via `gh` CLI
- [ ] Multimodal screenshots → MiMo-V2.5 critique
- [ ] Web dashboard

## License

MIT
