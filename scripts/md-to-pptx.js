/**
 * md-to-pptx.js
 *
 * Converts a MARP markdown presentation to an editable .pptx file
 * using pptxgenjs. All text, tables, and layout elements are native
 * PowerPoint objects — fully editable and copy-pasteable into a
 * corporate template.
 *
 * Usage:
 *   node scripts/md-to-pptx.js presentations/oxy-executive-briefing.md
 *   node scripts/md-to-pptx.js presentations/oxy-executive-briefing.md --output presentations/oxy-deck.pptx
 *
 * Prerequisites:
 *   npm install -g pptxgenjs
 *   (run once from the project root)
 */

const fs   = require("fs");
const path = require("path");
const pptx = require("pptxgenjs");

// ── CLI args ──────────────────────────────────────────────────────────────────
const args   = process.argv.slice(2);
const input  = args.find(a => !a.startsWith("--"));
const outArg = args.indexOf("--output");
if (!input) {
  console.error("Usage: node scripts/md-to-pptx.js <input.md> [--output <output.pptx>]");
  process.exit(1);
}
const inputPath  = path.resolve(input);
const outputPath = outArg !== -1
  ? path.resolve(args[outArg + 1])
  : inputPath.replace(/\.md$/, ".pptx");

// ── Design tokens — plain, corporate-friendly palette ────────────────────────
const T = {
  // Colors (no # prefix — pptxgenjs requirement)
  bg:          "FFFFFF",
  titleBg:     "1A1A2E",   // dark navy for title slide
  heading:     "1A1A2E",   // dark navy headings
  accent:      "E8A020",   // Oxy amber
  bodyText:    "2D2D2D",
  mutedText:   "666666",
  tableHeader: "1A1A2E",
  tableHeaderFg: "FFFFFF",
  tableRow1:   "F7F7F7",
  tableRow2:   "FFFFFF",
  tableBorder: "CCCCCC",
  urgentBg:    "FFF3CD",
  urgentFg:    "7D4A00",
  codeBg:      "F4F4F4",

  // Fonts
  fontHead: "Calibri",
  fontBody: "Calibri",
  fontMono: "Courier New",

  // Sizes (pt)
  titleSize:   40,
  subtitleSize:22,
  h2Size:      28,
  bodySize:    16,
  tableHead:   13,
  tableBody:   12,
  captionSize: 11,
  monoSize:    11,

  // Layout (inches, 16:9 = 10 × 5.625)
  W:     10,
  H:     5.625,
  margin:0.5,
  headH: 0.75,
};

// ── Parse MARP markdown ───────────────────────────────────────────────────────

function parseMarp(src) {
  // Strip YAML frontmatter
  const withoutFront = src.replace(/^---[\s\S]*?---\n/, "");

  // Split on slide separators (--- on its own line)
  const rawSlides = withoutFront.split(/\n---\n/);

  return rawSlides
    .map(s => s.trim())
    .filter(s => s.length > 0)
    .map(parseSlide);
}

function parseSlide(raw) {
  // Extract MARP directives like <!-- _class: invert -->
  const directives = {};
  const cleaned = raw.replace(/<!--\s*([\s\S]*?)\s*-->/g, (_, inner) => {
    inner.trim().split("\n").forEach(line => {
      const m = line.match(/^_?(\w+)\s*:\s*(.+)$/);
      if (m) directives[m[1].trim()] = m[2].trim();
    });
    return "";
  }).trim();

  // Extract H1 or H2 heading as the slide title
  const h1Match  = cleaned.match(/^#\s+(.+)$/m);
  const h2Match  = cleaned.match(/^##\s+(.+)$/m);
  const heading  = (h1Match || h2Match)?.[1]?.trim() ?? "";
  const isH1     = !!h1Match;

  // Body = everything after the first heading line
  const headingLine = (h1Match || h2Match)?.[0] ?? "";
  const body = cleaned
    .replace(headingLine, "")
    .replace(/^###\s+/gm, "")   // flatten H3 — treat as bold body text
    .trim();

  // Detect two-column layout (CSS grid div pattern from MARP command)
  // Use the opening tag position, not a lazy match — the lazy match stops at the
  // first inner </div> and gives extractDivContent incomplete HTML.
  let leftCol = null, rightCol = null;
  const colsTagMatch = body.match(/<div[^>]*class=["']cols["'][^>]*>/);
  if (colsTagMatch) {
    const afterCols = body.slice(
      body.indexOf(colsTagMatch[0]) + colsTagMatch[0].length
    );
    leftCol  = extractDivContent(afterCols, 0);
    rightCol = extractDivContent(afterCols, 1);
  }

  // Detect table
  const tableMatch = body.match(/((?:\|.+\|\n?)+)/);
  const tableData  = tableMatch ? parseTable(tableMatch[1]) : null;

  // Detect code / ASCII block
  const codeMatch = body.match(/```[\w]*\n([\s\S]*?)```/);
  const codeBlock = codeMatch ? codeMatch[1] : null;

  // Plain paragraphs (after removing tables and code blocks)
  const plainBody = body
    .replace(/```[\w]*\n[\s\S]*?```/g, "")
    .replace(/((?:\|.+\|\n?)+)/g, "")
    .replace(/<div[\s\S]*?<\/div>/g, "")
    .trim();

  return {
    heading,
    isH1,
    directives,
    body,
    plainBody,
    tableData,
    codeBlock,
    leftCol,
    rightCol,
    isTwoCol: !!(leftCol && rightCol),
    isTitle: isH1 && !h2Match,
  };
}

function extractDivContent(html, index) {
  // Extract <div>...</div> blocks at top level
  const divs = [];
  let depth = 0, start = -1;
  for (let i = 0; i < html.length; i++) {
    if (html.slice(i, i + 4) === "<div") { if (depth === 0) start = i; depth++; }
    if (html.slice(i, i + 6) === "</div>") {
      depth--;
      if (depth === 0 && start !== -1) {
        divs.push(html.slice(start, i + 6).replace(/<\/?div[^>]*>/g, "").trim());
        start = -1;
      }
    }
  }
  return divs[index] ?? null;
}

function parseTable(raw) {
  const rows = raw.trim().split("\n").filter(r => !/^\|[-| :]+\|$/.test(r.trim()));
  return rows.map(row =>
    row.split("|").slice(1, -1).map(cell => cell.trim())
  );
}

// ── Text parsing helpers ──────────────────────────────────────────────────────

// Convert a plain markdown body string to a pptxgenjs rich text array
function bodyToRichText(md) {
  const lines = md.split("\n");
  const runs  = [];

  lines.forEach((line, li) => {
    const isLast = li === lines.length - 1;

    if (!line.trim()) {
      if (!isLast) runs.push({ text: "", options: { breakLine: true } });
      return;
    }

    // Inline bold **text** and *italic* parsing
    const parts = parseInline(line.trim());
    parts.forEach((part, pi) => {
      const isLastPart = pi === parts.length - 1;
      runs.push({
        text: part.text,
        options: {
          bold:      part.bold   || false,
          italic:    part.italic || false,
          color:     part.bold ? T.heading : T.bodyText,
          fontSize:  T.bodySize,
          fontFace:  T.fontBody,
          breakLine: isLastPart && !isLast,
        },
      });
    });
  });

  return runs;
}

function parseInline(text) {
  const parts = [];
  const re    = /\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`/g;
  let last    = 0, m;
  while ((m = re.exec(text)) !== null) {
    if (m.index > last) parts.push({ text: text.slice(last, m.index) });
    if (m[1]) parts.push({ text: m[1], bold: true });
    else if (m[2]) parts.push({ text: m[2], italic: true });
    else if (m[3]) parts.push({ text: m[3], mono: true });
    last = re.lastIndex;
  }
  if (last < text.length) parts.push({ text: text.slice(last) });
  return parts;
}

// Strip all markdown syntax to plain text (for table cells, etc.)
function stripMd(s) {
  return s
    .replace(/\*\*(.+?)\*\*/g, "$1")
    .replace(/\*(.+?)\*/g,     "$1")
    .replace(/`(.+?)`/g,       "$1")
    .replace(/⚠\s*/g,          "! ")
    .replace(/[🟢🟡🔴⚫]/g,    (e) =>
      ({ "🟢": "[FAR]", "🟡": "[APPR]", "🔴": "[NEAR]", "⚫": "[N/A]" }[e] ?? e)
    )
    .trim();
}

// ── Slide builders ────────────────────────────────────────────────────────────

function addTitleSlide(pres, slide) {
  const s = pres.addSlide();
  s.background = { color: T.titleBg };

  // Amber accent bar
  s.addShape(pres.ShapeType.rect, {
    x: 0, y: T.H - 0.08, w: T.W, h: 0.08,
    fill: { color: T.accent }, line: { color: T.accent },
  });

  // Main title
  s.addText(slide.heading, {
    x: T.margin, y: 1.4, w: T.W - T.margin * 2, h: 1.4,
    fontSize: T.titleSize, fontFace: T.fontHead,
    bold: true, color: "FFFFFF",
    align: "center", valign: "middle",
  });

  // Subtitle / body if present
  if (slide.plainBody) {
    s.addText(stripMd(slide.plainBody), {
      x: T.margin, y: 3.0, w: T.W - T.margin * 2, h: 1.0,
      fontSize: T.subtitleSize, fontFace: T.fontBody,
      color: T.accent, align: "center", italic: true,
    });
  }
}

function addContentSlide(pres, slide, index, total) {
  const s = pres.addSlide();
  s.background = { color: T.bg };

  // Heading bar background
  s.addShape(pres.ShapeType.rect, {
    x: 0, y: 0, w: T.W, h: 0.72,
    fill: { color: T.heading }, line: { color: T.heading },
  });

  // Amber left accent on heading
  s.addShape(pres.ShapeType.rect, {
    x: 0, y: 0, w: 0.06, h: 0.72,
    fill: { color: T.accent }, line: { color: T.accent },
  });

  // Heading text — strip urgency markers for clean PPTX heading
  const headingText = slide.heading.replace(/^[⚠!]\s*/, "");
  const isUrgent    = /^[⚠!]/.test(slide.heading);

  s.addText(headingText, {
    x: 0.18, y: 0, w: T.W - 0.28, h: 0.72,
    fontSize: T.h2Size, fontFace: T.fontHead,
    bold: true, color: "FFFFFF",
    valign: "middle", margin: 0,
  });

  // Urgent flag badge
  if (isUrgent) {
    s.addShape(pres.ShapeType.rect, {
      x: T.W - 1.8, y: 0.14, w: 1.3, h: 0.44,
      fill: { color: T.accent }, line: { color: T.accent }, rectRadius: 0.05,
    });
    s.addText("ACTION NOW", {
      x: T.W - 1.8, y: 0.14, w: 1.3, h: 0.44,
      fontSize: 9, fontFace: T.fontHead, bold: true,
      color: "000000", align: "center", valign: "middle", margin: 0,
    });
  }

  const bodyTop  = 0.88;
  const bodyH    = T.H - bodyTop - 0.22;
  const bodyW    = T.W - T.margin * 2;

  // Two-column layout
  if (slide.isTwoCol) {
    const colW = (bodyW - 0.3) / 2;
    addBodyText(s, slide.leftCol,  T.margin,           bodyTop, colW, bodyH);
    addBodyText(s, slide.rightCol, T.margin + colW + 0.3, bodyTop, colW, bodyH);
    // Vertical divider
    s.addShape(pres.ShapeType.line, {
      x: T.margin + colW + 0.1, y: bodyTop,
      w: 0, h: bodyH,
      line: { color: T.tableBorder, width: 0.75 },
    });
  }

  // Table slide
  else if (slide.tableData && slide.tableData.length > 1) {
    if (slide.plainBody && !slide.plainBody.match(/\|/)) {
      // Stack: intro text above, table below.
      // Estimate intro height dynamically: count non-empty lines, estimate wrapping.
      // bodyW ≈ 9 inches; at T.bodySize pt, roughly (bodyW * 72 / T.bodySize * 1.4) chars/line.
      const charsPerLine = Math.floor((bodyW * 72 / T.bodySize) * 1.4);
      const introTextLines = slide.plainBody.split("\n").filter(l => l.trim().length > 0);
      const wrappedLines = introTextLines.reduce((sum, line) => {
        return sum + Math.max(1, Math.ceil(stripMd(line).length / charsPerLine));
      }, 0);
      const lineH = (T.bodySize * 1.4) / 72;  // inches per line at current font + leading
      const introH = Math.min(wrappedLines * lineH + 0.12, bodyH * 0.35);
      addBodyText(s, slide.plainBody, T.margin, bodyTop, bodyW, introH);
      addTable(s, slide.tableData, T.margin, bodyTop + introH + 0.08, bodyW, bodyH - introH - 0.08);
    } else {
      addTable(s, slide.tableData, T.margin, bodyTop, bodyW, bodyH);
    }
  }

  // Code / ASCII block
  else if (slide.codeBlock) {
    if (slide.plainBody) {
      // Stack: code block above, plain body (inline-code lines) below
      const codeLines = (slide.codeBlock.match(/\n/g) || []).length + 1;
      const codeH = Math.min(Math.max(codeLines * 0.21 + 0.2, 1.0), bodyH * 0.65);
      addCodeBlock(s, slide.codeBlock, T.margin, bodyTop, bodyW, codeH);
      addBodyText(s, slide.plainBody, T.margin, bodyTop + codeH + 0.1, bodyW, bodyH - codeH - 0.1);
    } else {
      addCodeBlock(s, slide.codeBlock, T.margin, bodyTop, bodyW, bodyH);
    }
  }

  // Plain body text
  else if (slide.plainBody) {
    addBodyText(s, slide.plainBody, T.margin, bodyTop, bodyW, bodyH);
  }

  // Page number
  s.addText(`${index + 1} / ${total}`, {
    x: T.W - 1.1, y: T.H - 0.22, w: 0.9, h: 0.2,
    fontSize: 9, color: T.mutedText, align: "right", margin: 0,
  });
}

function addBodyText(slide, md, x, y, w, h) {
  if (!md || !md.trim()) return;
  const rich = bodyToRichText(md);
  if (rich.length === 0) return;
  slide.addText(rich, {
    x, y, w, h,
    fontSize:  T.bodySize,
    fontFace:  T.fontBody,
    color:     T.bodyText,
    valign:    "top",
    autoFit:   true,
  });
}

function addTable(slide, rows, x, y, w, h) {
  if (!rows || rows.length < 2) return;

  const header   = rows[0];
  const dataRows = rows.slice(1);
  const colCount = header.length;

  // Content-aware column widths: proportion based on max cell content length per column
  const maxLens = header.map((_, ci) => {
    const hLen = stripMd(header[ci]).length;
    const dMax = dataRows.reduce(
      (mx, row) => Math.max(mx, stripMd(row[ci] || "").length), 0
    );
    return Math.max(hLen, dMax, 4);
  });
  const totalLen = maxLens.reduce((a, b) => a + b, 0);
  const minW = 0.5;
  let colW = maxLens.map(len => Math.max(minW, (len / totalLen) * w));
  const colSum = colW.reduce((a, b) => a + b, 0);
  colW = colW.map(c => (c / colSum) * w);

  // Smaller font for large tables to prevent row-height overflow
  const isLargeTable = rows.length > 9;
  const hFontSz = isLargeTable ? 11 : T.tableHead;
  const bFontSz = isLargeTable ? 10 : T.tableBody;
  const cellMargin = isLargeTable ? [3, 6, 3, 6] : [4, 6, 4, 6];

  const tableRows = [
    // Header row
    header.map(cell => ({
      text: stripMd(cell),
      options: {
        bold:     true,
        fontSize: hFontSz,
        fontFace: T.fontHead,
        color:    T.tableHeaderFg,
        fill:     { color: T.tableHeader },
        align:    "center",
        valign:   "middle",
        margin:   cellMargin,
      },
    })),
    // Data rows
    ...dataRows.map((row, ri) =>
      row.map(cell => ({
        text: stripMd(cell),
        options: {
          fontSize: bFontSz,
          fontFace: T.fontBody,
          color:    T.bodyText,
          fill:     { color: ri % 2 === 0 ? T.tableRow1 : T.tableRow2 },
          align:    "left",
          valign:   "middle",
          margin:   cellMargin,
        },
      }))
    ),
  ];

  slide.addTable(tableRows, {
    x, y, w, h,
    colW,
    border: { type: "solid", pt: 0.5, color: T.tableBorder },
  });
}

function addCodeBlock(slide, code, x, y, w, h) {
  slide.addShape("rect", {
    x, y, w, h,
    fill: { color: T.codeBg },
    line: { color: T.tableBorder, width: 0.5 },
  });
  slide.addText(code.trim(), {
    x:       x + 0.12,
    y:       y + 0.08,
    w:       w - 0.24,
    h:       h - 0.16,
    fontSize:T.monoSize,
    fontFace:T.fontMono,
    color:   T.bodyText,
    valign:  "top",
    autoFit: true,
  });
}

// ── Main ──────────────────────────────────────────────────────────────────────

function main() {
  if (!fs.existsSync(inputPath)) {
    console.error(`Input file not found: ${inputPath}`);
    process.exit(1);
  }

  const src    = fs.readFileSync(inputPath, "utf8");
  const slides = parseMarp(src);

  console.log(`Parsed ${slides.length} slides from ${path.basename(inputPath)}`);

  const pres = new pptx();
  pres.layout = "LAYOUT_16x9";
  pres.title  = "Oxy Cost Factor Tracker — Executive Briefing";
  pres.author = "Generated by oxy-cost-tracker";

  const contentSlides = slides.filter(s => !s.isTitle);
  let   contentIndex  = 0;

  slides.forEach(slide => {
    if (slide.isTitle) {
      addTitleSlide(pres, slide);
    } else {
      addContentSlide(pres, slide, contentIndex, contentSlides.length);
      contentIndex++;
    }
  });

  pres.writeFile({ fileName: outputPath })
    .then(() => {
      console.log(`✓ Written to: ${outputPath}`);
      console.log("");
      console.log("Tips for pasting into your corporate template:");
      console.log("  1. Open both files in PowerPoint");
      console.log("  2. In the Outline view, select all slides from this file");
      console.log("  3. Paste into your corporate template — text and tables remain editable");
      console.log("  4. Apply your corporate slide master to reformat headings and fonts");
    })
    .catch(err => {
      console.error("Error writing .pptx:", err);
      process.exit(1);
    });
}

main();
