# The Houseplant's Complaint, One Line

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-brightgreen.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Entry for [The Houseplant's Complaint, One Line](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb) on make.fun.

## The line

> Seven days without water. My leaves are crisps, my soil is dust — soon I'll be potpourri.

A thirsty houseplant texts its owner after a week of neglect: dry, deadpan,
and specific — leaves turning to crisps, soil to dust, and the plant itself
one dry week away from becoming potpourri. No plea, no pun, just the
accusation, with the strongest word saved for the end.

## How it works

`main.py` (Python 3, standard library only) writes that single line to
`entry.txt` in the output directory (`$ENTRY_OUTPUT_DIR`, default `/output`).
The output is deterministic: the same bytes on every run.

```sh
python3 main.py
```

## Files

- `main.py` — writes the entry line to `entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet claim file
