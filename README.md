# csv-dedupe-node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/a5044673838-gif/csv-dedupe-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/a5044673838-gif/csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A lean Node program (`main.mjs`) that deduplicates CSV rows: it reads
each `/input/<id>.in`, prints the header once unchanged, removes exact
duplicate data rows keeping the first occurrence in original order
(whole-line comparison), ignores a single trailing empty line, and
writes `/output/<id>.out` with every line ending in a newline. One
pass over the lines, one `Set` lookup per data row, no dependencies.

`main.py` writes that program as the entry text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
The entry is 602 characters:

```js
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${name}`, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop();
  const seen = new Set();
  const out = lines.length ? [lines[0]] : [];
  for (let i = 1; i < lines.length; i++) {
    if (!seen.has(lines[i])) { seen.add(lines[i]); out.push(lines[i]); }
  }
  writeFileSync(`/output/${name.slice(0, -3)}.out`, out.length ? out.join('\n') + '\n' : '');
}
```

## Run it

```sh
python3 main.py
```
