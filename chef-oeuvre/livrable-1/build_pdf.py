#!/usr/bin/env python3
"""Assemble les fichiers Markdown de livrable-1/ et génère Livrable-1-Alex-Tsan.pdf (style académique épuré monochrome)."""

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
    """Convert inline Markdown (**bold**, *italic*, `code`, <u>underline</u>) safely."""
    tokens = []

    def repl_code(m):
        idx = len(tokens)
        tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00TOK{idx}\x00"

    def repl_underline(m):
        idx = len(tokens)
        inner = html.escape(m.group(1))
        inner = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", inner)
        tokens.append(f"<u>{inner}</u>")
        return f"\x00TOK{idx}\x00"

    text = re.sub(r"`([^`]+)`", repl_code, text)
    text = re.sub(r"<u>(.*?)</u>", repl_underline, text)
    text = html.escape(text)
    # Bold (allowing nested italic) then italic
    text = re.sub(r"\*\*((?:(?!\*\*).)+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    for idx, token in enumerate(tokens):
        text = text.replace(f"\x00TOK{idx}\x00", token)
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

        if re.match(r"^-{3,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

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
            i += 1
            code_body = "\n".join(block)
            if lang == "mermaid":
                out.append(
                    f'<div class="mermaid-wrap"><div class="mermaid">\n{html.escape(code_body)}\n</div></div>'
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
            i += 2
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

        # Unordered list
        if re.match(r"^[*•]\s+", stripped):
            items = []
            while i < n and re.match(r"^[*•]\s+", lines[i].strip()):
                item_text = re.sub(r"^[*•]\s+", "", lines[i].strip())
                items.append(f"<li>{inline_md(item_text)}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        # Paragraph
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

    title_match = re.search(r"(?m)^#\s+(.*)$", cover_part)
    subtitle_match = re.search(r"(?m)^##\s+(.*)$", cover_part)
    author_match = re.search(r"Auteur\s*:\s*(.*)", cover_part)
    year_match = re.search(r"Année universitaire\s*:\s*(.*)", cover_part)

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
        <div class="cover-kicker">Rapport intermédiaire d'alternance</div>
        <hr class="cover-rule">
        <h1 class="cover-title">{inline_md(title)}</h1>
        <p class="cover-subtitle">{inline_md(subtitle)}</p>
        <hr class="cover-rule">
        <div class="cover-author">
          <div>Auteur : {inline_md(author)}</div>
          <div>Année universitaire : {inline_md(year)}</div>
        </div>
      </div>

      <div class="cover-meta">
        <table class="cover-table">
          <tbody>{meta_html}</tbody>
        </table>
      </div>

      <div class="cover-footer">
        Airbus Defence and Space · BMS et Audit Interne · Décembre 2026
      </div>
    </section>
    """

    resume_html = md_to_html(resume_part, [], collect_toc=False)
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
      <div class="resume-section">
        {resume_html}
      </div>
      <hr class="subtle-rule">
      <div class="toc-section">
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
  @page {{
    size: A4;
    margin: 16mm 16mm 16mm 16mm;
    @top-left {{
      content: "Livrable 1 · Alex TSAN";
      font-family: 'Liberation Serif', 'DejaVu Serif', serif;
      font-size: 8pt;
      color: #666666;
    }}
    @top-right {{
      content: "Master 2 IAFA · Université de Toulouse";
      font-family: 'Liberation Serif', 'DejaVu Serif', serif;
      font-size: 8pt;
      color: #666666;
    }}
    @bottom-center {{
      content: counter(page) " / " counter(pages);
      font-family: 'Liberation Serif', 'DejaVu Serif', serif;
      font-size: 8.5pt;
      color: #444444;
    }}
  }}

  @page :first {{
    margin: 20mm 20mm 20mm 20mm;
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
    @bottom-center {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}

  body {{
    font-family: 'Liberation Serif', 'DejaVu Serif', Georgia, serif;
    font-size: 9.5pt;
    line-height: 1.42;
    color: #111111;
    margin: 0;
    padding: 0;
    text-align: justify;
    hyphens: auto;
  }}

  /* Page de garde sobre */
  .cover-page {{
    min-height: 255mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    text-align: center;
    page-break-after: always;
  }}
  .cover-top {{
    padding-top: 6mm;
  }}
  .cover-uni {{
    font-size: 13pt;
    font-weight: 700;
    letter-spacing: 1pt;
    color: #000000;
  }}
  .cover-prog {{
    font-size: 10.5pt;
    color: #222222;
    margin-top: 5pt;
  }}
  .cover-ue {{
    font-size: 9.8pt;
    color: #444444;
    margin-top: 3pt;
  }}
  .cover-main {{
    margin: 14mm 0;
  }}
  .cover-kicker {{
    font-size: 9.5pt;
    text-transform: uppercase;
    letter-spacing: 1.2pt;
    color: #444444;
    margin-bottom: 10pt;
  }}
  .cover-rule {{
    border: none;
    border-top: 0.8pt solid #222222;
    margin: 12pt auto;
    width: 100%;
  }}
  .cover-title {{
    font-size: 22pt;
    font-weight: 700;
    color: #000000;
    margin: 8pt 0 10pt 0;
    border: none;
    padding: 0;
    text-align: center;
  }}
  .cover-subtitle {{
    font-size: 12.5pt;
    line-height: 1.45;
    font-weight: 400;
    color: #1a1a1a;
    margin: 0 0 8pt 0;
    text-align: center;
  }}
  .cover-author {{
    margin-top: 14pt;
    font-size: 10.5pt;
    line-height: 1.6;
    color: #111111;
  }}
  .cover-meta {{
    margin: 4mm auto;
    width: 88%;
  }}
  .cover-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 9.5pt;
    border-top: 1pt solid #222222;
    border-bottom: 1pt solid #222222;
  }}
  .cover-table th, .cover-table td {{
    padding: 6.5pt 8pt;
    border-bottom: 0.4pt solid #d0d0d0;
    text-align: left;
  }}
  .cover-table tr:last-child th,
  .cover-table tr:last-child td {{
    border-bottom: none;
  }}
  .cover-table th {{
    width: 36%;
    font-weight: 700;
    color: #111111;
    background: transparent;
  }}
  .cover-footer {{
    font-size: 9pt;
    color: #555555;
    padding-bottom: 2mm;
  }}

  /* Résumé + Table des matières */
  .front-matter {{
    page-break-after: always;
  }}
  .resume-section h2 {{
    margin-top: 0;
    margin-bottom: 6pt;
    font-size: 12pt;
    color: #000000;
  }}
  .resume-section p {{
    font-size: 8.8pt;
    line-height: 1.35;
    margin: 0 0 4.5pt 0;
  }}
  .subtle-rule {{
    border: none;
    border-top: 0.6pt solid #cccccc;
    margin: 9pt 0;
  }}
  .toc-section h2 {{
    font-size: 11.5pt;
    color: #000000;
    margin: 0 0 5pt 0;
  }}
  .toc-list {{
    list-style: none;
    padding: 0;
    margin: 0;
  }}
  .toc-list li {{
    margin: 1pt 0;
    line-height: 1.28;
  }}
  .toc-list a {{
    text-decoration: none;
    color: #111111;
  }}
  .toc-l1 {{
    font-weight: 700;
    font-size: 9.1pt;
    margin-top: 4pt !important;
  }}
  .toc-l2 {{
    padding-left: 14pt;
    font-size: 8.5pt;
    color: #333333;
  }}

  /* Corps du rapport */
  .section-break {{
    page-break-before: always;
  }}
  .report-section + .report-section:not(.section-break) {{
    margin-top: 18pt;
  }}
  h1 {{
    font-size: 14.5pt;
    font-weight: 700;
    color: #000000;
    border-bottom: 0.8pt solid #333333;
    padding-bottom: 3pt;
    margin: 0 0 8pt 0;
    break-after: avoid;
    text-align: left;
  }}
  h2 {{
    font-size: 11.4pt;
    font-weight: 700;
    color: #111111;
    margin: 12pt 0 5pt 0;
    break-after: avoid;
    text-align: left;
  }}
  h3 {{
    font-size: 10.2pt;
    font-weight: 700;
    color: #222222;
    margin: 9pt 0 3.5pt 0;
    break-after: avoid;
    text-align: left;
  }}
  p {{
    margin: 0 0 6pt 0;
    orphans: 3;
    widows: 3;
  }}
  ol, ul {{
    margin: 3pt 0 7pt 0;
    padding-left: 16pt;
  }}
  li {{
    margin-bottom: 3pt;
  }}
  u {{
    text-decoration: underline;
    text-underline-offset: 2pt;
    text-decoration-thickness: 0.6pt;
  }}
  code {{
    font-family: 'Liberation Mono', 'DejaVu Sans Mono', monospace;
    font-size: 8.3pt;
    background: #f3f3f3;
    color: #111111;
    padding: 0.5pt 3pt;
    border-radius: 2pt;
  }}
  hr {{
    border: none;
    border-top: 0.5pt solid #cccccc;
    margin: 10pt 0;
  }}

  /* Tableaux style booktabs (académique sobre) */
  .table-wrap {{
    margin: 9pt 0 11pt 0;
    break-inside: avoid;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 8.6pt;
    line-height: 1.36;
    text-align: left;
    border-top: 1pt solid #111111;
    border-bottom: 1pt solid #111111;
  }}
  thead th {{
    background: #f5f5f5;
    color: #000000;
    font-weight: 700;
    padding: 5pt 6.5pt;
    border-bottom: 0.8pt solid #222222;
  }}
  tbody td {{
    padding: 4.5pt 6.5pt;
    border-bottom: 0.4pt solid #dcdcdc;
    vertical-align: top;
  }}
  tbody tr:last-child td {{
    border-bottom: none;
  }}

  /* Diagrammes Mermaid monochromes sans fioriture */
  .mermaid-wrap {{
    margin: 8pt 0 10pt 0;
    padding: 4pt 0;
    text-align: center;
    break-inside: avoid;
  }}
  .mermaid svg {{
    max-width: 100% !important;
    max-height: 92mm !important;
    height: auto !important;
    font-family: 'Liberation Sans', 'Lato', sans-serif !important;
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
      curve: 'linear'
    }},
    themeVariables: {{
      primaryColor: '#ffffff',
      primaryTextColor: '#111111',
      primaryBorderColor: '#333333',
      lineColor: '#333333',
      secondaryColor: '#f7f7f7',
      tertiaryColor: '#ffffff',
      clusterBkg: '#fafafa',
      clusterBorder: '#666666',
      fontFamily: 'Liberation Sans, Lato, sans-serif',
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
        subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"Markdown assemblé : {OUTPUT_MD}")
        print(f"PDF généré : {OUTPUT_PDF} ({OUTPUT_PDF.stat().st_size // 1024} Ko)")
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)


if __name__ == "__main__":
    build()
