# STATUS: KDP AI Metadata Optimization Guide

## What Was Built

This project is a substantive beginner manual in Markdown/HTML format for indie KDP authors using free local AI to optimize book metadata.

### Components

- **`docs/`** — 4 comprehensive Markdown chapters covering the complete workflow:
  - `introduction.md` — Why metadata matters, the problem with expensive/cloud tools, and how local AI solves it
  - `keyword-research.md` — Step-by-step keyword research using local LLMs, backend keyword selection, Amazon validation, and common pitfalls
  - `category-research.md` — KDP category hierarchy research, browse node selection, scoring categories, and common pitfalls
  - `prompts.md` — Prompt engineering principles, 5 ready-to-use prompt templates (category research, keyword expansion, book description, A/B testing), model recommendations, and verification guidance

- **`scripts/generate_html.py`** — Generates a static HTML site (`static.html`) from the Markdown docs using Python + BeautifulSoup. Includes navigation, styled sections, tables, and footer with MIT license credit.

- **`requirements.txt`** — Project dependencies: `markdown>=3.6`, `beautifulsoup4>=4.12`

- **`README.md`** — Project overview, usage commands, philosophy, and credits

- **`LICENSE`** — MIT License with copyright (c) 2026 Asdale Dynamics, LLC

- **`idea.md`** — Problem statement and original project conception

### How to Run It

1. **Install Ollama** from <https://ollama.ai/download> (required for local LLMs)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Ollama and pull a model:**
   ```bash
   ollama serve
   ollama pull llama3.2:3b
   ```

4. **Run the guide locally:**
   ```bash
   python -m docs.guide
   ```

5. **Generate static HTML:**
   ```bash
   python scripts/generate_html.py
   ```
   Output: `static.html` in the project root

6. **View the HTML:**
   Open `static.html` in any web browser

### Verification Results

- HTML generation: **PASS** — `python scripts/generate_html.py` produces valid `static.html` with all 4 doc sections and navigation
- Markdown content: **PASS** — All 4 chapter files are well-structured and complete
- LICENSE: **PASS** — MIT License present with correct copyright (c) 2026 Asdale Dynamics, LLC
- README credits: **PASS** — Asdale Dynamics, LLC credited in README and footer
- Privacy-first: **PASS** — No API keys required, all processing runs locally via Ollama

### Known Gaps

- Full A/B testing workflow not implemented as automated script (manual process described in docs)
- Amazon category browse tree data not embedded (requires manual Amazon verification per the guide)
- No test suite established
- HTML markdown conversion is basic (tables, headers, bold/italic, links) — not a full markdown parser
- No Python `if __name__ == "__main__"` entry point for `python -m docs.guide` (placeholder for future expansion)