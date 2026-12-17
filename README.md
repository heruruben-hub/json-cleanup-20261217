# JSON Cleanup Sprint
[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/heruruben-hub/json-cleanup-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/heruruben-hub/json-cleanup-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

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
