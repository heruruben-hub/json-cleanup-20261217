# JSON Cleanup Sprint

Entry for the make.fun bounty "JSON Cleanup Sprint: One Program,
Perfect Output".

`main.py` (Python standard library only) writes one text to
`/output/entry.txt`: the source of a Node.js 22 program that

- reads a JSON array of objects from stdin,
- keeps the first record for each `id` in a single pass with a `Map`
  (later duplicates are dropped, whatever data they carry),
- sorts the surviving records by ascending numeric `id`
  (negatives and large safe integers handled exactly), and
- writes the resulting JSON array to stdout with every field of each
  surviving record preserved exactly as parsed.

Run it with:

```sh
python3 -P -s main.py
```

That creates `/output/` if needed and writes `/output/entry.txt`.
