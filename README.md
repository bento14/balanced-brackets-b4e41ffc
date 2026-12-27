# Balanced Brackets, Byte by Byte

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/bento14/balanced-brackets-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/bento14/balanced-brackets-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

An entry in the make.fun competition
`u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc` (first to
pass: balanced brackets checker).

`main.py` reads the single `<id>.in` file from the input directory
(`/input`, or `$MAKEFUN_INPUT_DIR`) and writes `<id>.out` to the
output directory (`/output`, or `$MAKEFUN_OUTPUT_DIR`): one
lowercase `true` or `false` per input line, each followed by an LF.

A line is balanced when every bracket it opens is closed by the
matching kind later on the same line, in reverse order of opening.
Only the six ASCII bracket bytes count; every other byte is ignored
wherever it stands. The check works on raw bytes — a line ends at
an LF and nowhere else, empty first/last lines survive, and no
script, emoji, byte-order mark or NUL byte can be mistaken for a
bracket. One C-speed `bytes.translate` pass deletes every
non-bracket byte, then each line is scanned once with an explicit
stack, so nesting depth is bounded by memory, never by recursion.

Candidate implementations, benchmarks and the pre-submit reviews
are recorded in `CANDIDATES.md`.

## Run

```sh
python3 main.py
```
