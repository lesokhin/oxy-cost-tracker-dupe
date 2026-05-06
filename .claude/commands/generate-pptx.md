# /generate-pptx

Convert the MARP markdown presentation to an editable .pptx file.
All text, tables, and structure are native PowerPoint objects —
fully selectable, editable, and copy-pasteable into a corporate template.

## Prerequisites (run once)
```bash
npm install -g pptxgenjs
```

## Steps

1. Find the most recent dated briefing file in `presentations/`:
   ```bash
   ls presentations/oxy-executive-briefing-*.md | sort | tail -1
   ```
   If none exists, run `/generate-executive-briefing` first.
   The filename format is `oxy-executive-briefing-[Mon]-[DD]-[YYYY].md`.

2. Run the conversion script using that dated filename:
   ```bash
   node scripts/md-to-pptx.js presentations/oxy-executive-briefing-[Mon]-[DD]-[YYYY].md
   ```
   Output: `presentations/oxy-executive-briefing-[Mon]-[DD]-[YYYY].pptx`

3. Confirm the file was created and print the file path for the user

4. Print the paste instructions:
   - Open both the generated .pptx and your corporate template in PowerPoint
   - In the generated file: View → Outline to see all slide text
   - Select all slides (Ctrl+A in slide panel), Copy
   - In your corporate template: right-click in slide panel → "Keep Source Formatting" or "Use Destination Theme"
   - "Use Destination Theme" will apply your corporate fonts and colors automatically
   - Text, tables, and layout stay editable throughout

## If the script errors

Most common issue: pptxgenjs not installed globally
```bash
npm install -g pptxgenjs
```

If node is not found:
- macOS: `brew install node`
- Windows: download from nodejs.org
- The minimum version is Node.js 16

## To regenerate with a custom output path
```bash
node scripts/md-to-pptx.js presentations/oxy-executive-briefing.md --output presentations/oxy-exec-2026-05.pptx
```

## What the output contains

Each slide in the .pptx has:
- Heading: editable text box with dark navy background bar
- Body text: editable text box with inline bold/italic preserved
- Tables: native PowerPoint tables (not images) — cells are editable
- Two-column slides: two side-by-side text boxes with a divider line
- Code/ASCII blocks: monospace text in a light grey box
- Slide numbers: bottom-right of each content slide
- Urgent flag: amber "ACTION NOW" badge on slides flagged ⚠ in the source

What it does NOT contain:
- Any images (MARP theme CSS, colors, backgrounds are stripped to white/navy)
- Slide master — the output uses inline formatting only, making it easy to
  apply your corporate slide master without conflicts
