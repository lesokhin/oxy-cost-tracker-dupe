# Presentations

MARP-generated executive presentations from the Oxy Cost Factor Tracker.

## How to generate

Run in Claude Code after a weekly scan and configuration exploration:

```
/generate-executive-briefing
```

Claude Code writes `oxy-executive-briefing.md` to this directory.
Then run MARP CLI to render it:

```bash
# Install MARP once (if not already installed)
npm install -g @marp-team/marp-cli

# HTML — shareable, self-contained
marp presentations/oxy-executive-briefing.md \
  --html --allow-local-files \
  --output presentations/oxy-executive-briefing.html

# PDF — for email or printing
marp presentations/oxy-executive-briefing.md \
  --pdf --allow-local-files \
  --output presentations/oxy-executive-briefing.pdf
```

## How to generate an editable .pptx

For pasting into a corporate PowerPoint template, generate a .pptx
with fully editable text, tables, and layout — not a rendered image.

```bash
# Install pptxgenjs once
npm install -g pptxgenjs

# Generate editable .pptx from the MARP source
node scripts/md-to-pptx.js presentations/oxy-executive-briefing.md
```

Output: `presentations/oxy-executive-briefing.pptx`

Or run in Claude Code:
```
/generate-pptx
```

### Pasting into your corporate template

1. Open both files in PowerPoint
2. In the generated file: select all slides in the slide panel (Ctrl+A)
3. Copy (Ctrl+C)
4. In your corporate template: right-click in the slide panel
5. Choose **"Use Destination Theme"** — this applies your corporate fonts,
   colors, and slide master automatically while keeping all text editable

All text, table cells, and layout elements remain fully editable after pasting.

## File naming convention

Generated files are overwritten each run. If you want to keep a version,
rename it before running again:

```bash
mv presentations/oxy-executive-briefing.md \
   presentations/oxy-executive-briefing-2026-05-03.md
```

## Files in this directory

| File | Description |
|---|---|
| `oxy-executive-briefing.md` | Latest generated MARP source (overwritten each run) |
| `oxy-executive-briefing.html` | Latest rendered HTML |
| `oxy-executive-briefing.pdf` | Latest rendered PDF |

## Prerequisites

- Node.js 18+ installed
- `npm install -g @marp-team/marp-cli` run once
- Chrome or Chromium installed (required for PDF export by MARP)

To check Chrome is available to MARP:
```bash
marp --version
```
If PDF export fails, install Chromium:
```bash
# macOS
brew install chromium

# Ubuntu/Debian
apt-get install chromium-browser
```
