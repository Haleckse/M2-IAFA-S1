#!/usr/bin/env python3
"""Assemble les fichiers Markdown de livrable-1/ et génère Livrable-1-Alex-Tsan.pdf."""

import html
import os
import re
import subprocess
import tempfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SECTION_FILES = [
    "00-page-de-garde.md",
    "01-introduction-contexte.md",
    "02-etat-de-l-art.md",
    "03-methodes-et-approches.md",
    "04-premieres-experimentations.md",
    "05-gestion-de-projet.md",
    "06-conclusion-perspectives.md",
    "07-bibliographie-glossaire.md",
]
OUTPUT_MD = BASE_DIR / "rapport-complet.md"
OUTPUT_PDF = BASE_DIR / "Livrable-1-Alex-Tsan.pdf"


def slugify(text: str) -> str:
    s = re.sub(r"[*_`]", "", text).lower()
    s = re.sub(r"[^a-z0-9àâäéèêëïîôöùûüç]+", "-", s).strip("-")
    return s or "section"


def inline_md(text: str) -> str:
    """Convert inline Markdown (**bold**, *italic*, `code`) safely."""
    # Protect inline code first
    code_tokens = []

    def repl_code(m):
        idx = len(code_tokens)
        code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{idx}\x00"

    text = re.sub(r"`([^`]+)`", repl_code, text)
    text = html.escape(text)
    # Bold (allowing nested italic) then italic
    text = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    for idx, token in enumerate(code_tokens):
        text = text.replace(f"\x00CODE{idx}\x00", token)
    return text


def md_to_html(md_text: str, toc: list, collect_toc: bool = True) -> str:
    lines = md_text.splitlines()
    out = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Raw div wrappers (from cover page if passed)
        if stripped.startswith("<div") or stripped == "</div>":
            out.append(stripped)
            i += 1
            continue

        # Fenced code block (including mermaid)
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            i += 1
            block = []
            while i < n and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            code_body = "\n".join(block)
            if lang == "mermaid":
                out.append(
                    f'<div class="mermaid-card"><div class="mermaid">\n{html.escape(code_body)}\n</div></div>'
                )
            else:
                out.append(f"<pre><code>{html.escape(code_body)}</code></pre>")
            continue

        # Headings
        m_head = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if m_head:
            level = len(m_head.group(1))
            raw_title = m_head.group(2).strip()
            anchor = slugify(raw_title)
            if collect_toc and level in (1, 2):
                toc.append((level, raw_title, anchor))
            out.append(f'<h{level} id="{anchor}">{inline_md(raw_title)}</h{level}>')
            i += 1
            continue

        # Markdown table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2  # skip header and separator
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            table_html = ['<div class="table-wrap"><table><thead><tr>']
            for h in headers:
                table_html.append(f"<th>{inline_md(h)}</th>")
            table_html.append("</tr></thead><tbody>")
            for row in rows:
                table_html.append("<tr>")
                for c in row:
                    table_html.append(f"<td>{inline_md(c)}</td>")
                table_html.append("</tr>")
            table_html.append("</tbody></table></div>")
            out.append("".join(table_html))
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_text = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{inline_md(item_text)}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        # Unordered list (fallback)
        if re.match(r"^[*•]\s+", stripped):
            items = []
            while i < n and re.match(r"^[*•]\s+", lines[i].strip()):
                item_text = re.sub(r"^[*•]\s+", "", lines[i].strip())
                items.append(f"<li>{inline_md(item_text)}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Paragraph (collect consecutive non-special lines)
        para_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith("#")
                or nxt.startswith("```")
                or nxt.startswith("|")
                or re.match(r"^-{3,}$", nxt)
                or re.match(r"^\d+\.\s+", nxt)
                or nxt.startswith("<div")
                or nxt == "</div>"
            ):
                break
            para_lines.append(nxt)
            i += 1
        out.append(f"<p>{inline_md(' '.join(para_lines))}</p>")

    return "\n".join(out)


def parse_cover_and_abstract(cover_md: str):
    """Split 00-page-de-garde.md into cover part and Résumé part."""
    parts = re.split(r"(?m)^##\s+Résumé\s*$", cover_md, maxsplit=1)
    cover_part = parts[0].strip()
    resume_part = ("## Résumé\n" + parts[1].strip()) if len(parts) > 1 else ""

    # Extract key fields from cover_part to build a polished academic cover page
    title_match = re.search(r"(?m)^#\s+(.*)$", cover_part)
    subtitle_match = re.search(r"(?m)^##\s+(.*)$", cover_part)
    author_match = re.search(r"Auteur\s*:\s*(.*)", cover_part)
    year_match = re.search(r"Année universitaire\s*:\s*(.*)", cover_part)

    # Extract metadata table
    meta_rows = []
    for line in cover_part.splitlines():
        s = line.strip()
        if s.startswith("|") and not re.match(r"^\|[\s:\-|]+\|$", s):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if len(cells) >= 2 and cells[0].lower() != "champ":
                meta_rows.append((cells[0], cells[1]))

    title = title_match.group(1).strip() if title_match else "LIVRABLE 1"
    subtitle = subtitle_match.group(1).strip() if subtitle_match else ""
    author = author_match.group(1).strip() if author_match else "Alex TSAN"
    year = year_match.group(1).strip() if year_match else "2026/2027"

    meta_html = "".join(
        f"<tr><th>{inline_md(k)}</th><td>{inline_md(v)}</td></tr>" for k, v in meta_rows
    )

    cover_html = f"""
    <section class="cover-page">
      <div class="cover-top">
        <div class="cover-uni">UNIVERSITÉ DE TOULOUSE</div>
        <div class="cover-prog">Master 2 Informatique · Parcours <em>Intelligence Artificielle : Fondements et Applications (IAFA)</em></div>
        <div class="cover-ue">Unité d'Enseignement : Chef d'œuvre</div>
      </div>

      <div class="cover-main">
        <div class="cover-badge">Rapport intermédiaire d'alternance</div>
        <h1 class="cover-title">{inline_md(title)}</h1>
        <div class="cover-accent"></div>
        <p class="cover-subtitle">{inline_md(subtitle)}</p>
      </div>

      <div class="cover-meta">
        <div class="cover-author-block">
          <div><span class="meta-label">Auteur</span><span class="meta-value">{inline_md(author)}</span></div>
          <div><span class="meta-label">Année universitaire</span><span class="meta-value">{inline_md(year)}</span></div>
        </div>
        <table class="cover-table">
          <tbody>{meta_html}</tbody>
        </table>
      </div>

      <div class="cover-footer">
        Airbus Defence and Space · Business Management System (BMS) · Décembre 2026
      </div>
    </section>
    """

    resume_html = md_to_html(resume_part, [], collect_toc=False)
    # Remove trailing <hr> from resume if present
    resume_html = re.sub(r"<hr>\s*$", "", resume_html.strip())
    return cover_html, resume_html


def build():
    # 1. Assemble unified Markdown
    assembled = []
    for fname in SECTION_FILES:
        content = (BASE_DIR / fname).read_text(encoding="utf-8").strip()
        assembled.append(content)
    OUTPUT_MD.write_text("\n\n---\n\n".join(assembled) + "\n", encoding="utf-8")

    # 2. Build HTML
    cover_md = (BASE_DIR / SECTION_FILES[0]).read_text(encoding="utf-8")
    cover_html, resume_html = parse_cover_and_abstract(cover_md)

    toc = []
    body_sections = []
    for idx, fname in enumerate(SECTION_FILES[1:], start=1):
        md = (BASE_DIR / fname).read_text(encoding="utf-8")
        sec_html = md_to_html(md, toc, collect_toc=True)
        cls = "report-section section-break" if idx == 7 else "report-section"
        body_sections.append(f'<section class="{cls}">\n{sec_html}\n</section>')

    toc_items = []
    for level, raw_title, anchor in toc:
        cls = "toc-l1" if level == 1 else "toc-l2"
        toc_items.append(
            f'<li class="{cls}"><a href="#{anchor}">{inline_md(raw_title)}</a></li>'
        )
    toc_html = f"""
    <section class="front-matter">
      <div class="resume-box">
        {resume_html}
      </div>
      <div class="toc-box">
        <h2>Table des matières</h2>
        <ul class="toc-list">
          {"".join(toc_items)}
        </ul>
      </div>
    </section>
    """

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Livrable 1 : Alex TSAN (M2 IAFA)</title>
<style>
  :root {{
    --navy: #00205B;
    --navy-light: #1e428a;
    --accent: #0077b6;
    --bg-soft: #f5f7fb;
    --border: #d7dfec;
    --text: #1c2430;
    --muted: #526075;
  }}

  @page {{
    size: A4;
    margin: 16mm 15mm 16mm 15mm;
    @top-left {{
      content: "Livrable 1 · M2 IAFA · Université de Toulouse";
      font-family: 'Lato', 'Noto Sans', sans-serif;
      font-size: 7.5pt;
      color: #6b788e;
      border-bottom: 0.4pt solid #dce3ee;
      padding-bottom: 3pt;
      margin-bottom: 4pt;
    }}
    @top-right {{
      content: "Alex TSAN · Airbus Defence and Space (BMS)";
      font-family: 'Lato', 'Noto Sans', sans-serif;
      font-size: 7.5pt;
      color: #6b788e;
      border-bottom: 0.4pt solid #dce3ee;
      padding-bottom: 3pt;
      margin-bottom: 4pt;
    }}
    @bottom-center {{
      content: "Page " counter(page) " / " counter(pages);
      font-family: 'Lato', 'Noto Sans', sans-serif;
      font-size: 8pt;
      color: #526075;
    }}
  }}

  @page :first {{
    margin: 0;
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}

  body {{
    font-family: 'Lato', 'Noto Sans', 'Liberation Sans', sans-serif;
    font-size: 9.2pt;
    line-height: 1.42;
    color: var(--text);
    margin: 0;
    padding: 0;
    text-align: justify;
    hyphens: auto;
  }}

  /* Cover page */
  .cover-page {{
    width: 210mm;
    height: 297mm;
    padding: 24mm 22mm 20mm 22mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    background: linear-gradient(180deg, #f7f9fd 0%, #ffffff 32%, #ffffff 100%);
    border-top: 8mm solid var(--navy);
    page-break-after: always;
    text-align: left;
  }}
  .cover-top {{
    border-bottom: 1pt solid var(--border);
    padding-bottom: 12pt;
  }}
  .cover-uni {{
    font-size: 13pt;
    font-weight: 900;
    letter-spacing: 1.4pt;
    color: var(--navy);
  }}
  .cover-prog {{
    font-size: 10pt;
    color: var(--text);
    margin-top: 4pt;
  }}
  .cover-ue {{
    font-size: 9.2pt;
    color: var(--muted);
    margin-top: 2pt;
  }}
  .cover-main {{
    margin: 18pt 0;
  }}
  .cover-badge {{
    display: inline-block;
    background: var(--bg-soft);
    color: var(--navy);
    border: 0.8pt solid #c4d2ea;
    border-radius: 3pt;
    padding: 4pt 10pt;
    font-size: 8.5pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8pt;
    margin-bottom: 12pt;
  }}
  .cover-title {{
    font-size: 28pt;
    font-weight: 900;
    color: var(--navy);
    margin: 0 0 10pt 0;
    letter-spacing: 0.5pt;
    border: none;
    padding: 0;
  }}
  .cover-accent {{
    width: 64pt;
    height: 3.5pt;
    background: var(--accent);
    margin-bottom: 14pt;
  }}
  .cover-subtitle {{
    font-size: 13.5pt;
    line-height: 1.45;
    font-weight: 600;
    color: #24344d;
    margin: 0;
    text-align: left;
  }}
  .cover-author-block {{
    display: flex;
    justify-content: space-between;
    background: var(--navy);
    color: #ffffff;
    padding: 12pt 16pt;
    border-radius: 4pt;
    margin-bottom: 14pt;
  }}
  .cover-author-block .meta-label {{
    display: block;
    font-size: 7.5pt;
    text-transform: uppercase;
    letter-spacing: 0.7pt;
    color: #b7c9e8;
  }}
  .cover-author-block .meta-value {{
    font-size: 11pt;
    font-weight: 700;
  }}
  .cover-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 9.5pt;
  }}
  .cover-table th, .cover-table td {{
    padding: 7.5pt 10pt;
    border: 0.6pt solid var(--border);
    text-align: left;
  }}
  .cover-table th {{
    width: 34%;
    background: var(--bg-soft);
    color: var(--navy);
    font-weight: 700;
  }}
  .cover-footer {{
    font-size: 8.5pt;
    color: var(--muted);
    border-top: 0.8pt solid var(--border);
    padding-top: 10pt;
    text-align: center;
  }}

  /* Front matter (Résumé + TOC) */
  .front-matter {{
    page-break-after: always;
  }}
  .resume-box {{
    background: var(--bg-soft);
    border-left: 3pt solid var(--navy);
    padding: 8pt 12pt;
    border-radius: 0 4pt 4pt 0;
    margin-bottom: 12pt;
  }}
  .resume-box h2 {{
    margin-top: 0;
    margin-bottom: 4pt;
    font-size: 11.2pt;
    border: none;
    padding: 0;
  }}
  .resume-box p {{
    font-size: 8.6pt;
    line-height: 1.36;
    margin: 4pt 0;
  }}
  .toc-box h2 {{
    font-size: 11.8pt;
    color: var(--navy);
    border-bottom: 1.2pt solid var(--navy);
    padding-bottom: 3pt;
    margin: 4pt 0 6pt 0;
  }}
  .toc-list {{
    list-style: none;
    padding: 0;
    margin: 0;
  }}
  .toc-list li {{
    margin: 1.4pt 0;
    line-height: 1.3;
  }}
  .toc-list a {{
    text-decoration: none;
    color: var(--text);
  }}
  .toc-l1 {{
    font-weight: 700;
    font-size: 9pt;
    color: var(--navy);
    margin-top: 4.5pt !important;
  }}
  .toc-l1 a {{
    color: var(--navy);
  }}
  .toc-l2 {{
    padding-left: 14pt;
    font-size: 8.3pt;
    color: var(--muted);
  }}

  /* Report sections */
  .section-break {{
    page-break-before: always;
  }}
  .report-section + .report-section:not(.section-break) {{
    margin-top: 16pt;
  }}
  h1 {{
    font-size: 14.5pt;
    font-weight: 900;
    color: var(--navy);
    border-bottom: 1.4pt solid var(--navy);
    padding-bottom: 3pt;
    margin: 0 0 8pt 0;
    break-after: avoid;
    text-align: left;
  }}
  h2 {{
    font-size: 11.2pt;
    font-weight: 700;
    color: var(--navy-light);
    margin: 11pt 0 5pt 0;
    break-after: avoid;
    text-align: left;
  }}
  h3 {{
    font-size: 9.9pt;
    font-weight: 700;
    color: #2c3e55;
    margin: 8pt 0 3.5pt 0;
    break-after: avoid;
    text-align: left;
  }}
  p {{
    margin: 0 0 5.5pt 0;
    orphans: 3;
    widows: 3;
  }}
  ol, ul {{
    margin: 3pt 0 6.5pt 0;
    padding-left: 15pt;
  }}
  li {{
    margin-bottom: 3pt;
  }}
  code {{
    font-family: 'Liberation Mono', 'DejaVu Sans Mono', monospace;
    font-size: 8.4pt;
    background: #eef2f8;
    color: #0b2d63;
    padding: 1pt 3.5pt;
    border-radius: 2.5pt;
  }}
  hr {{
    border: none;
    border-top: 0.6pt solid var(--border);
    margin: 10pt 0;
  }}

  /* Tables */
  .table-wrap {{
    margin: 9pt 0 11pt 0;
    break-inside: avoid;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 8.4pt;
    line-height: 1.35;
    text-align: left;
  }}
  thead th {{
    background: var(--navy);
    color: #ffffff;
    font-weight: 700;
    padding: 5.5pt 7pt;
    border: 0.5pt solid var(--navy);
  }}
  tbody td {{
    padding: 5pt 7pt;
    border: 0.5pt solid var(--border);
    vertical-align: top;
  }}
  tbody tr:nth-child(even) {{
    background: #f8fafd;
  }}

  /* Mermaid diagrams */
  .mermaid-card {{
    margin: 7pt 0 9pt 0;
    padding: 6pt 8pt;
    background: #fafcff;
    border: 0.7pt solid var(--border);
    border-radius: 4pt;
    text-align: center;
    break-inside: avoid;
  }}
  .mermaid svg {{
    max-width: 100% !important;
    max-height: 98mm !important;
    height: auto !important;
    font-family: 'Lato', 'Noto Sans', sans-serif !important;
  }}
</style>
</head>
<body>
{cover_html}
{toc_html}
{"".join(body_sections)}

<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>
  mermaid.initialize({{
    startOnLoad: true,
    theme: 'base',
    flowchart: {{
      useMaxWidth: true,
      htmlLabels: true,
      curve: 'basis'
    }},
    themeVariables: {{
      primaryColor: '#eef3fb',
      primaryTextColor: '#132644',
      primaryBorderColor: '#00205B',
      lineColor: '#36588c',
      secondaryColor: '#f5f8fd',
      tertiaryColor: '#ffffff',
      fontFamily: 'Lato, Noto Sans, sans-serif',
      fontSize: '12px'
    }}
  }});
</script>
</body>
</html>
"""

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tmp:
        tmp.write(full_html)
        tmp_html = tmp.name

    try:
        cmd = [
            "google-chrome",
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--virtual-time-budget=12000",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUTPUT_PDF}",
            f"file://{tmp_html}",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"Markdown assemblé : {OUTPUT_MD}")
        print(f"PDF généré : {OUTPUT_PDF} ({OUTPUT_PDF.stat().st_size // 1024} Ko)")
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)


if __name__ == "__main__":
    build()
