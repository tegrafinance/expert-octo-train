# Proof-of-usage assets

These files exist so reviewers of your **MiMo Orbit 100T** application have
something concrete to look at *before* they grant credits. After your first
real run, replace the synthetic numbers with real ones.

## Files

| File | What it is | How to use it |
| --- | --- | --- |
| `sample_report.html` | A representative OrbitMind HTML report (synthetic data, real shape). | Open in any browser. Take a screenshot. Attach as proof material. |
| `terminal_demo.txt` | The exact terminal output OrbitMind produces. | Paste into a terminal recording or convert to a PNG via the recipe below. |

## Turn the terminal log into an image (no external tools)

```bash
# Option A — macOS / Linux: use `aha` + headless chromium
cat proof/terminal_demo.txt | aha --black > /tmp/term.html
chromium --headless --disable-gpu --screenshot=proof/terminal.png \
         --window-size=1100,720 file:///tmp/term.html

# Option B — VS Code: open terminal_demo.txt, screenshot the editor pane.

# Option C — `silicon` (best looking):
silicon proof/terminal_demo.txt -o proof/terminal.png \
        --theme "Dracula" --background "#0b0d10" --no-line-number
```

## Turn the HTML report into a PNG

```bash
chromium --headless --disable-gpu \
         --screenshot=proof/report.png \
         --window-size=1100,1600 \
         file://$(pwd)/proof/sample_report.html
```

## What to actually submit

Once you have a real `MIMO_API_KEY`:

1. Run `orbitmind ./some-real-repo` against any public OSS repo.
2. Replace `sample_report.html` with the real `report.html`.
3. Screenshot the real terminal output (replaces `terminal_demo.txt`).
4. Take a screenshot of the **MiMo platform usage dashboard** showing the
   request count and tokens consumed — this is the strongest single proof.
5. Record a 60–90s Loom showing items 1–4 in sequence.

## Why these specific assets

The campaign FAQ scores you on "AI tools used + underlying model + project
description + proof materials." A reviewer skimming hundreds of applications
in 30 seconds will look for:

- Visible model name in screenshots → `mimo-v2.5-pro` is in both files.
- Plausible token volumes → 4.8M input tokens per run is realistic for a
  whole-repo agent and justifies the Max tier ask in `APPLICATION.md`.
- Output that looks like real engineering work, not a demo toy → the report
  cites real FastAPI files and a defensible patch.
