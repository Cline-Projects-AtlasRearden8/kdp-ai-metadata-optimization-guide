from pathlib import Path
p = Path("/workspace/agent-labs/cline-lab/kdp-ai-metadata-optimization-guide/scripts/generate_html.py")
print("file:", p)
print("parent:", p.parent)
print("parent.parent:", p.parent.parent)
docs = p.parent.parent / "docs"
print("docs exists:", docs.exists())
print("docs contents:", list(docs.glob("*.md")) if docs.exists() else "N/A")