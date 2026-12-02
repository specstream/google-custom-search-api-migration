"""List every line in a codebase that calls Google's Custom Search JSON API, with the replacement host.

    python scan/find_cse_calls.py path/to/your/repo
"""

import os
import re
import sys

PATTERN = re.compile(r"(https?://)?(www|customsearch)\.googleapis\.com(/customsearch/v1)?|customsearch[\"']?\s*,\s*[\"']v1|GoogleSearchAPIWrapper|google_pse")
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"}
SUFFIXES = (".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".go", ".rb", ".php", ".java", ".kt", ".cs", ".rs", ".sh", ".env", ".yaml", ".yml", ".toml", ".json")


def scan(root: str):
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if not name.endswith(SUFFIXES):
                continue
            path = os.path.join(folder, name)
            try:
                with open(path, encoding="utf-8", errors="ignore") as handle:
                    for number, line in enumerate(handle, 1):
                        if PATTERN.search(line):
                            yield path, number, line.strip()
            except OSError:
                continue


if __name__ == "__main__":
    hits = list(scan(sys.argv[1] if len(sys.argv) > 1 else "."))
    for path, number, line in hits:
        print(f"{path}:{number}: {line[:160]}")
    print(f"\n{len(hits)} line(s). Set the host to https://api.specstream.ai and the key to your SpecStream key.")
