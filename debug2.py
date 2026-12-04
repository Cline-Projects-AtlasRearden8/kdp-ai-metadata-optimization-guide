#!/usr/bin/env python3
f = open("/workspace/agent-labs/cline-lab/kdp-ai-metadata-optimization-guide/static.html")
content = f.read()
f.close()
print(content[:3000])