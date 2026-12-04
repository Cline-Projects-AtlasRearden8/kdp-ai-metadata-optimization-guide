#!/usr/bin/env python3
"""
Generate static HTML from the KDP AI Metadata Optimization Guide markdown docs.
Converts all .md files in the docs/ directory to a single HTML page.
"""

import sys
from pathlib import Path

# Resolve paths relative to the project root
SCRIPT_PATH = Path(__file__).resolve()
PROJECT_DIR = SCRIPT_PATH.parent.parent
DOCS_DIR = PROJECT_DIR / "docs"


def md_to_html(md_text):
    """Convert markdown text to basic HTML rendering."""
    import re

    # Headers
    html = md_text
    for level in range(1, 7):
        html = html.replace(f"#{'#' * level} ", f"<h{level}>")
        html = html.replace(f"\n#{'#' * level} ", f"</h{level}>\n")
        html = html.replace(f"#{'#' * level}\n", f"<h{level}>")
        html = html.replace(f"\n#{'#' * level}\n", f"</h{level}>\n")

    # Bold and italic (must do ** first before *)
    html = html.replace("**", "<strong>")
    html = html.replace("**", "</strong>")
    html = html.replace("*", "<em>")
    html = html.replace("*", "</em>")

    # Links [text](url)
    html = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', html)

    # Tables
    lines = html.split('\n')
    in_table = False
    result_lines = []

    for line in lines:
        if line.startswith('|') and line.endswith('|'):
            in_table = True
            cells = [c.strip() for c in line.strip('|').split('|')]
            if cells and cells[0]:
                result_lines.append('<tr>')
                for c in cells:
                    result_lines.append(f'<td>{c}</td>')
                result_lines.append('</tr>')
        else:
            if in_table:
                in_table = False
                result_lines.append('</table>')
            result_lines.append(line)

    if in_table:
        result_lines.append('</table>')

    return '\n'.join(result_lines)


def generate_page():
    """Generate the full HTML page from all markdown docs."""
    # Collect all markdown files sorted by name
    md_files = sorted(DOCS_DIR.glob("*.md"))

    html_sections = []

    for md_file in md_files:
        title = md_file.stem.replace('-', ' ').replace('_', ' ')
        # Read the first line as heading if it starts with #
        content = md_file.read_text(encoding='utf-8')

        # Extract the main title from the first # heading or use filename
        first_line = content.split('\n')[0]
        if first_line.startswith('#'):
            section_title = first_line
        else:
            section_title = title

        html_content = md_to_html(content)

        section = f'''
  <section id="{md_file.stem}" class="doc-section">
    <h2>{section_title}</h2>
    <div class="doc-content">
{html_content}
    </div>
  </section>'''
        html_sections.append(section)

    # Navigation
    nav_items = ''
    for md_file in md_files:
        nav_items += f'    <li><a href="#{md_file.stem}">{md_file.stem.replace("-", " ").title()}</a></li>\n'

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KDP AI Metadata Optimization Guide</title>
    <style>
        body {{ font-family: system-ui, sans-serif; max-width: 800px; margin: 0 auto; padding: 2rem; line-height: 1.6; color: #333; }}
        h1, h2, h3 {{ color: #2c3e50; }}
        nav {{ background: #f8f9fa; padding: 1rem; margin-bottom: 2rem; border-radius: 6px; }}
        nav a {{ margin-right: 1rem; color: #2c3e50; text-decoration: none; }}
        .doc-section {{ margin-bottom: 3rem; }}
        table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; }}
        th, td {{ border: 1px solid #ddd; padding: 0.5rem; text-align: left; }}
        th {{ background-color: #e9ecef; }}
        code {{ background: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
        pre {{ background: #f4f4f4; padding: 1rem; overflow-x: auto; border-radius: 4px; }}
        .footer {{ margin-top: 3rem; padding-top: 2rem; border-top: 1px solid #dee2e6; color: #666; font-size: 0.9em; }}
    </style>
</head>
<body>
<nav>
    <h2>KDP AI Metadata Optimization Guide</h2>
    <ul>
{nav_items}
    </ul>
</nav>

{''.join(html_sections)}

<div class="footer">
    &copy; 2026 Asdale Dynamics, LLC. MIT LICENSE.<br>
    <a href="https://ollama.ai">Ollama</a> | Local AI only | No API keys required
</div>
</body>
</html>'''

    return html


if __name__ == "__main__":
    html = generate_page()
    output_path = PROJECT_DIR / "static.html"
    output_path.write_text(html, encoding='utf-8')
    print(f"Generated static HTML to {output_path}")