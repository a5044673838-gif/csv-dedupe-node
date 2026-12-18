#!/usr/bin/env python3
"""Write the CSV dedupe Node program (main.mjs text) as the entry.

The entry program reads each /input/<id>.in CSV, prints the header
once unchanged, drops exact duplicate data rows keeping the first
occurrence in original order (whole-line comparison), ignores a
single trailing empty line, and writes /output/<id>.out with every
line ending in a newline. One pass, one Set: O(n) time, no deps.
"""

import os

ENTRY = """import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${name}`, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop();
  const seen = new Set();
  const out = lines.length ? [lines[0]] : [];
  for (let i = 1; i < lines.length; i++) {
    if (!seen.has(lines[i])) { seen.add(lines[i]); out.push(lines[i]); }
  }
  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\\n') + '\\n' : '');
}
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
