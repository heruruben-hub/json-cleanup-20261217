"""Write the JSON cleanup entry text to /output/entry.txt.

The entry is a Node.js 22 program (standard library only) that reads a
JSON array of objects from stdin, keeps the first record for each id,
sorts the survivors by ascending numeric id, and writes the resulting
JSON array to stdout with every field preserved.
"""

import os

ENTRY = """// JSON cleanup: first record per id, sorted by numeric id.
// Node.js 22, standard library only; stdin in, stdout out.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep first per id, drop later duplicates (has covers 0).
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric ascending: negatives first; < is exact for large safe ids.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : 1
);

// Output records as parsed, so every field is preserved.
process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
