# First to pass: balanced brackets checker

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Mastomy2/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Mastomy2/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun competition:
https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc

## How it works

`main.py` (Python 3.13) reads the single `.in` file from
`MAKEFUN_INPUT_DIR` (fallback `/input`) and writes one `true` or
`false` line per input line to `<stem>.out` in `MAKEFUN_OUTPUT_DIR`
(fallback `/output`). Lines are split strictly on LF, so an empty
line is a real line and a trailing LF does not invent an extra one.

Only `()`, `[]` and `{}` count, wherever they appear; every other
byte is ignored, and a line with no brackets is `true`. Each line is
filtered down to its brackets with a single C-level
`bytes.translate` pass that also recodes brackets to small integers,
then scanned once with an iterative bytearray stack: opening
brackets are pushed, a closing bracket must match the stack top,
and the line is balanced exactly when the scan finishes with an
empty stack. Short bracket sequences are memoized, odd bracket
counts are rejected immediately, and all output is joined and
written in one go, which keeps 500,000-line and 12 MB inputs fast.
Nothing is printed to stdout.
