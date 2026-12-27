# Candidates, benchmark, 3x analysis + 3x review

Slug: `u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc`
(first to pass: balanced brackets checker, $2 paid 1, deadline
2026-12-30 16:00 WIB). Fee: FREE verified 2026-12-27 — kit fresh
download `fee=null`, RULES.txt "There is no entry fee", kit CLI
`fee show` HTTP 404 `no_entry_fee` ("free to enter").

Why + skill: first-to-pass is a correctness gate over 12 hidden
tests (one wrong line fails a test; earliest all-pass entry wins,
runtime only has to stay inside 3s/10s caps), so the build is an
evaluation problem first and an implementation problem second.
Skills read fully + security-checked (methodology only, no scripts
run): eval-frameworks
(`skills/eval-frameworks/SKILL.md` — deterministic grader, task
dataset sliced by failure mode, regression tracking per change)
and python-pro (`skills/python-pro/SKILL.md` — stdlib first,
profile before optimizing, reduce per-item overhead).

## 3x analysis

1. Criteria/scoring (RULES.txt read in full): entry is `main.py`
   at repo root (Python 3.13, `python3 -P -s /bot/main.py`) OR
   `main.ts`, only one of the two; reads the only `/input/<id>.in`,
   writes `/output/<id>.out`, no arguments, stdout not judged
   (but >1 MiB fails — this entry prints nothing). Line ends at LF
   only; every line LF-terminated incl. last; empty line may be
   first/last (file ending in two LFs); no CR in files; VT/FF/
   U+001C-1F/U+0085/U+2028/U+2029/NUL/BOM are ordinary line
   content, so `splitlines` and trimming are both wrong. Only
   `()[]{}` count, anywhere (quotes, backslashes, comments, tags
   give no meaning); angle/wide/ornamental brackets are other
   characters. Output compared byte for byte: lowercase
   `true`/`false` + LF per input line, nothing forgiven. Bounds:
   500,000 lines, 12,000,000 bytes/file, 1,000,000 bytes/line,
   40,000 brackets/line, 10,800 open at once; hidden tests reach
   each bound; caps 10s (most-lines/deep/largest) else 3s incl.
   interpreter start; 1 CPU, 1024 MB, stdlib only, no network;
   run twice, same bytes (deterministic here). Only the earliest
   practice-passing entry runs on hidden tests, so correctness
   must be settled before the first submit — no fix-up entry.
2. Differentiation / winning pattern: the prize goes to the
   earliest entry passing all 12 hidden tests, so the lever is
   (a) submit a provably correct entry as early as possible and
   (b) keep worst-case runtime far inside caps. Byte-level
   processing removes whole failure families at once: UTF-8 lead/
   continuation bytes are >= 0x80, so no multibyte character,
   BOM or look-alike bracket can alias an ASCII bracket or LF;
   no decoding, no separator semantics, no locale. One C-speed
   `bytes.translate` deletes all non-bracket/non-LF bytes before
   any Python loop, so text-heavy files shrink first; the stack
   is an explicit `bytearray`, so 10,800-deep nests cannot hit a
   recursion limit; first mismatched closer ends the line scan.
3. Build weaknesses hunted: empty first/last lines (split keeps
   them; only the segment after the final LF is dropped); file
   of LFs only; empty file (0 verdicts); missing trailing LF
   (outside spec, still handled); CRLF (outside spec — CR is a
   non-bracket byte and is ignored, verdicts unchanged);
   separator/control characters inside lines; brackets in
   quotes/escapes/comments; crossing kinds `([)]`; closer-first;
   odd bracket count (shortcut added in the second editing pass);
   10,800-deep nest with a fault at depth; 40,000-bracket lines;
   500,000 lines; 12 MB files. Each is covered by the local
   oracle tests below. Residual risk: none known; the algorithm
   is the textbook stack check the rules themselves describe.

## Candidates benchmarked (local, Python 3.12, best of 3)

Four implementations, all agreeing with the independent oracle:
shipped `translate+split+stack`; `translate+single-pass`;
regex-per-line bracket extraction; naive decoded-text stack.

| input | shipped | single-pass | regex | text-stack |
|---|---|---|---|---|
| p1-practice 4.7MB/7,019 lines | 26 ms | 30 ms | 97 ms | 180 ms |
| p2-lines 500,000 lines | 168 ms | 119 ms | 657 ms | 161 ms |
| synthetic dense ~12MB brackets | 540 ms | 647 ms | 2,287 ms | 567 ms |
| synthetic texty ~12MB | 93 ms | 88 ms | 337 ms | 376 ms |
| synthetic deep nests 200x10,800 | 166 ms | 192 ms | 777 ms | 190 ms |

Shipped version wins or ties everywhere except 500k short lines
(single-pass 119 vs 168 ms), where both are ~60x inside the 10s
cap; it also breaks out of a line at the first mismatch, which
single-pass cannot. Regex pair-removal was rejected without
benchmarking: RULES.txt warns it runs 9-10s on deep nests.
Worst measured shipped run is 0.54s on a synthetic denser than
the largest hidden test (cap 10s); every 3s-cap shape is
<= 0.17s locally. Interpreter start (~20 ms) included in caps,
still orders of magnitude of headroom even at the graders'
reported ~4x slowdown.

## Correctness evidence (eval-frameworks: sliced, deterministic)

- All 5 public examples byte-exact vs `examples/reference`
  (ex1, ex2, ex3-corners, p1-practice, p2-lines), both via the
  `verdicts()` function and end-to-end through
  `MAKEFUN_INPUT_DIR`/`MAKEFUN_OUTPUT_DIR` with `python3 -P -s`
  + `cmp`. (No python3.13/docker on this machine; code uses only
  long-stable stdlib features, identical semantics on 3.13.)
- Independent oracle (decoded-text stack, separate code path)
  agrees on: every string of 0-7 brackets (335,923 lines) plus
  4,000 random lines mixing brackets with spaces, tab, VT, FF,
  NUL, angle brackets, quotes, backslash, U+2028/U+2029/U+0085,
  BOM, emoji and fullwidth brackets; deep nests (10,800, fault
  at depth, mixed kinds), 40,000-opener/closer runs, crossing
  repeats; empty-line files, LF-only file, single LF, empty
  file, no-trailing-LF, BOM+NUL file. 339,931-line blob total.
- Re-ran the full suite after the second editing pass
  (odd-count shortcut + reused stack): all PASS, timings above.

## 3x file review (before submit)

1. Compliance vs criteria/rules: single entrypoint `main.py` at
   root, no `main.ts`; stdlib only (`os`); reads env dirs with
   `/input`/`/output` fallback as grade-local requires; writes
   exactly `<id>.out`; prints nothing; deterministic; no
   network, no secrets, no code read from outside the repo;
   LICENSE (MIT) at root; repo created after the bounty opened
   (2026-12-27T01:01:52Z).
2. Entry contents: `main.py` hand-written in the builder
   session, genuine second editing pass (odd-count shortcut +
   stack reuse) after benchmarking; docstring states the LF-only
   and byte-level reasoning; no minified/generated/binary files.
3. Package: README carries the competition's three live badges
   (competition, rank, reward) with no template placeholders and
   links to make.fun; GitHub About set to the bounty page with
   topic `makefun`; CANDIDATES.md (this file) records fee
   evidence, why+skill, benchmark and reviews.
