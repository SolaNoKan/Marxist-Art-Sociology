import html
import os
import re

BASE_DIR = r"."
PAPER_DIR = os.path.join(BASE_DIR, "paper")

PAPERS = [
    {
        "lang": "zh-CN",
        "title": "马克思主义新艺术社会论——严谨修订版",
        "md_path": os.path.join(PAPER_DIR, "马克思主义新艺术社会论_严谨修订版.md"),
        "html_path": os.path.join(PAPER_DIR, "马克思主义新艺术社会论_严谨修订版.html"),
        "font_family": '"Microsoft YaHei", "Noto Serif SC", "PingFang SC", serif',
        "lang_bar": (
            '<nav class="lang-bar" aria-label="Language switch">'
            '<span class="lang-current">中文全文（当前）</span>'
            '<span class="lang-sep">|</span>'
            '<a href="./A_Neo_Marxist_Sociology_of_Art_Revised.html">English Full Text</a>'
            '<span class="lang-sep">|</span>'
            '<a href="https://github.com/SolaNoKan/Marxist-Art-Sociology">GitHub Repo</a>'
            "</nav>"
        ),
    },
    {
        "lang": "en",
        "title": "A Neo-Marxist Sociology of Art — Revised Edition",
        "md_path": os.path.join(PAPER_DIR, "A_Neo_Marxist_Sociology_of_Art_Revised.md"),
        "html_path": os.path.join(PAPER_DIR, "A_Neo_Marxist_Sociology_of_Art_Revised.html"),
        "font_family": 'Georgia, "Times New Roman", "Noto Serif", serif',
        "lang_bar": (
            '<nav class="lang-bar" aria-label="Language switch">'
            '<a href="./马克思主义新艺术社会论_严谨修订版.html">中文全文</a>'
            '<span class="lang-sep">|</span>'
            '<span class="lang-current">English Full Text (Current)</span>'
            '<span class="lang-sep">|</span>'
            '<a href="https://github.com/SolaNoKan/Marxist-Art-Sociology">GitHub Repo</a>'
            "</nav>"
        ),
    },
]


def inline_format(text: str) -> str:
    tokens: list[str] = []

    def stash(rendered: str) -> str:
        idx = len(tokens)
        tokens.append(rendered)
        return f"\x00TOK{idx}\x00"

    # Protect inline math ($...$) and inline code (`...`) before bold/italic parsing
    text = re.sub(r"\$(.+?)\$", lambda m: stash(f"${html.escape(m.group(1))}$"), text)
    text = re.sub(r"`([^`]+?)`", lambda m: stash(f"<code>{html.escape(m.group(1))}</code>"), text)
    text = re.sub(
        r"\[([^\]]+?)\]\((https?://[^\s)]+|[^)\s]+)\)",
        lambda m: stash(f'<a href="{html.escape(m.group(2), quote=True)}">{html.escape(m.group(1))}</a>'),
        text,
    )

    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    text = re.sub(r"\[\^(\d+)\]", r'<sup><a href="#fn-\1" class="fn-ref">[\1]</a></sup>', text)

    for idx, val in enumerate(tokens):
        text = text.replace(f"\x00TOK{idx}\x00", val)
    return text


def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    in_ul = False
    in_ol = False
    in_table = False
    table_rows: list[str] = []

    def close_lists() -> None:
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    def flush_table() -> None:
        nonlocal in_table, table_rows
        if not in_table:
            return
        out.append('<div class="table-wrap"><table>')
        for idx, row in enumerate(table_rows):
            cells = [c.strip() for c in row.strip("|").split("|")]
            if idx == 1 and all(set(c) <= set("-: ") for c in cells):
                continue
            tag = "th" if idx == 0 else "td"
            out.append("<tr>" + "".join(f"<{tag}>{inline_format(c)}</{tag}>" for c in cells) + "</tr>")
        out.append("</table></div>")
        in_table = False
        table_rows = []

    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            close_lists()
            flush_table()
            continue

        if stripped.startswith("|") and stripped.endswith("|"):
            close_lists()
            in_table = True
            table_rows.append(line)
            continue
        else:
            flush_table()

        if stripped == "---":
            close_lists()
            out.append("<hr />")
            continue

        if stripped.startswith("> "):
            close_lists()
            out.append(f"<blockquote>{inline_format(stripped[2:].strip())}</blockquote>")
            continue

        m_img = re.match(r"^!\[(.*?)\]\((.*?)\)$", stripped)
        if m_img:
            close_lists()
            alt, src = m_img.group(1), m_img.group(2)
            out.append(
                f'<figure><img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}" />'
                f"<figcaption>{html.escape(alt)}</figcaption></figure>"
            )
            continue

        m_fn = re.match(r"^\[\^(\d+)\]:\s*(.+)$", stripped)
        if m_fn:
            close_lists()
            fid, ftxt = m_fn.group(1), m_fn.group(2)
            out.append(f'<p class="footnote" id="fn-{fid}"><strong>[{fid}]</strong> {inline_format(ftxt)}</p>')
            continue

        if line.startswith("# "):
            close_lists()
            out.append(f"<h1>{inline_format(line[2:].strip())}</h1>")
        elif line.startswith("## "):
            close_lists()
            out.append(f"<h2>{inline_format(line[3:].strip())}</h2>")
        elif line.startswith("### "):
            close_lists()
            out.append(f"<h3>{inline_format(line[4:].strip())}</h3>")
        elif stripped.startswith("$$") and stripped.endswith("$$"):
            close_lists()
            out.append(f'<div class="math-block">{html.escape(stripped[2:-2].strip())}</div>')
        elif re.match(r"^[-*]\s+", stripped):
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            txt = re.sub(r"^[-*]\s+", "", stripped)
            out.append(f"<li>{inline_format(txt)}</li>")
        elif re.match(r"^\d+\.\s+", stripped):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            txt = re.sub(r"^\d+\.\s+", "", stripped)
            out.append(f"<li>{inline_format(txt)}</li>")
        else:
            close_lists()
            out.append(f"<p>{inline_format(stripped)}</p>")

    close_lists()
    flush_table()
    return "\n".join(out)


def build_one(cfg: dict) -> None:
    with open(cfg["md_path"], "r", encoding="utf-8") as f:
        md_text = f.read()
    body = md_to_html(md_text)
    full_html = f"""<!DOCTYPE html>
<html lang="{cfg['lang']}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(cfg['title'])}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}]}});"></script>
<style>
  :root {{
    --bg: #fdfcf9; --fg: #1b1f24; --muted: #57606a; --accent: #b8322c; --border: #d8dee4;
  }}
  body {{
    background: var(--bg); color: var(--fg);
    font-family: {cfg['font_family']};
    line-height: 1.82; max-width: 920px; margin: 28px auto 40px; padding: 0 28px 80px;
  }}
  .lang-bar {{
    display: flex; justify-content: flex-end; align-items: center; gap: 10px;
    font-size: 0.9em; padding: 8px 14px; margin-bottom: 18px;
    background: #f5f2eb; border: 1px solid var(--border); border-radius: 6px;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
  }}
  .lang-bar a {{ color: var(--accent); text-decoration: none; font-weight: 600; }}
  .lang-bar a:hover {{ text-decoration: underline; }}
  .lang-current {{ color: var(--fg); font-weight: 700; }}
  .lang-sep {{ color: var(--border); }}
  h1 {{ font-size: 2.05em; text-align: center; margin-bottom: 0.25em; color: #111; }}
  h2 {{ font-size: 1.42em; border-bottom: 2px solid var(--accent); padding-bottom: 6px; margin-top: 2.1em; color: #111; }}
  h3 {{ font-size: 1.15em; margin-top: 1.5em; color: #222; }}
  p {{ text-align: justify; margin: 0.85em 0; }}
  ul, ol {{ margin: 0.7em 0 0.9em 1.4em; }}
  li {{ margin: 0.35em 0; }}
  hr {{ border: 0; border-top: 1px solid var(--border); margin: 2em 0; }}
  blockquote {{ margin: 1em 0; padding: 8px 14px; background: #f7f5f0; border-left: 3px solid var(--muted); color: var(--muted); font-size: 0.94em; }}
  code {{ background: #f1efe9; padding: 1px 5px; border-radius: 3px; font-size: 0.9em; }}
  figure {{ margin: 1.6em 0; text-align: center; background: #fff; border: 1px solid var(--border); padding: 14px; border-radius: 8px; }}
  figure img {{ max-width: 100%; height: auto; border-radius: 4px; }}
  figcaption {{ font-size: 0.9em; color: var(--muted); margin-top: 8px; font-weight: bold; }}
  .table-wrap {{ overflow-x: auto; margin: 1.4em 0; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.93em; background: #fff; }}
  th, td {{ border: 1px solid var(--border); padding: 8px 11px; text-align: left; }}
  th {{ background: #f3f1eb; font-weight: bold; }}
  .math-block {{ text-align: center; font-size: 1.15em; margin: 1.2em 0; padding: 12px; background: #f7f5f0; border-left: 4px solid var(--accent); }}
  .fn-ref {{ color: var(--accent); text-decoration: none; font-weight: bold; }}
  .footnote {{ font-size: 0.88em; color: var(--muted); margin: 0.35em 0; line-height: 1.55; }}
  @media print {{
    .lang-bar {{ display: none; }}
    body {{ max-width: 100%; margin: 0; padding: 15mm; font-size: 10.5pt; }}
    figure {{ break-inside: avoid; }}
  }}
</style>
</head>
<body>
{cfg['lang_bar']}
{body}
<script>
document.addEventListener("DOMContentLoaded", function() {{
  document.querySelectorAll(".math-block").forEach(function(el) {{
    el.textContent = "$$" + el.textContent + "$$";
  }});
}});
</script>
</body>
</html>
"""
    with open(cfg["html_path"], "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Built HTML: {cfg['html_path']} ({os.path.getsize(cfg['html_path'])} bytes)")


def main() -> None:
    for cfg in PAPERS:
        build_one(cfg)


if __name__ == "__main__":
    main()
