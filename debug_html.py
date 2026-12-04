#!/usr/bin/env python3
import sys
sys.path.insert(0, "/workspace/agent-labs/cline-lab/kdp-ai-metadata-optimization-guide/scripts")
from generate_html import generate_page
import os
os.chdir("/workspace/agent-labs/cline-lab/kdp-ai-metadata-optimization-guide")
page = generate_page()

# Find nav section
nav_start = page.find("<nav")
nav_end = page.find("</nav>") + 5
print("NAV HTML:")
print(page[nav_start:nav_end])
print()

# Find all sections
section_starts = [m.start() for m in __import__('re').finditer(r'<section', page)]
section_ends = [page.find(f'</section>', s) for s in section_starts]
print(f"Found {len(section_starts)} sections")
for i, (s, e) in enumerate(zip(section_starts, section_ends)):
    print(f"Section {i}: {page[s:e][:100]}...")