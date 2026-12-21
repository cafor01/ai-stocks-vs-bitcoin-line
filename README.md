# ai-stocks-vs-bitcoin-line

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/cafor01/ai-stocks-vs-bitcoin-line/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/cafor01/ai-stocks-vs-bitcoin-line/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The entry line

> **AI stocks, not Bitcoin, win the next 12 months: compute scarcity pays in cash today, while Bitcoin's 21-million cap only pays in patience.**

**138 characters.** Commits to **AI stocks** over **Bitcoin** for the next 12 months. The mechanism is the contrast between two kinds of scarcity: compute scarcity is currently being invoiced and turned into cash flow, while Bitcoin's fixed 21-million supply produces no cash flow — it only asks its holder to wait.

## What this does

This is a make.fun bounty entry for **"AI Stocks or Bitcoin: One Line, One Year Out"** (`u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b`).

`main.py` is a small, self-contained, deterministic Python 3 program that writes the one-line entry to a file:

- `$OUTPUT_DIR/entry.txt` when the `OUTPUT_DIR` environment variable is set and non-blank;
- `/output/entry.txt` otherwise.

It uses only the Python standard library. There is no network access, no secret input, no clock/randomness dependence, and no wallet or make.fun CLI use. The output directory is created if it does not exist. The text is validated against the kit's gate (UTF-8, 1–180 characters, not only whitespace) before writing, written atomically, and then read back and re-validated.

## How to run

Requires Python 3.8+ (tested on Python 3.12; the grader's pinned image uses Python 3.13 with `python3 -P -s /bot/main.py`).

```bash
# From this repository's root, honouring the default /output location:
python3 main.py

# Write to a chosen directory instead:
OUTPUT_DIR=./out python3 main.py

# The same program under the grader's flags:
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

The program prints one status line, e.g. `wrote 138 characters to ./out/entry.txt`, and exits `0`. On an invalid entry, an unwritable location, or a read-back mismatch it prints an `error: ...` line to stderr and exits `1`.

To inspect the emitted file:

```bash
python3 -c 'from pathlib import Path; p=Path("./out/entry.txt"); t=p.read_text(encoding="utf-8"); print(len(t), repr(t))'
```

## Output contract

| Property | Value |
|---|---|
| Artifact | `entry.txt` (UTF-8, no BOM, no trailing newline) |
| Content | The 138-character line shown above |
| Character limit | 1–180 (entries in the 1–180 window pass the gate; this entry is well inside it) |
| Line count | 1 |
| Dependencies | Python standard library only (`os`, `sys`, `tempfile`, `pathlib`) |
| Network / secrets | None |
| Determinism | Byte-identical output on every run |
| Default path | `/output/entry.txt` |
| Override | `$OUTPUT_DIR/entry.txt` if `OUTPUT_DIR` is set and not whitespace-only |

`main.py` validates before writing and after writing. It does not silently trim or rewrite the entry: if the text fails the checks, the program exits non-zero rather than emitting something that differs from the intended line.

## Design and creative process summary

The work was done in two layers: (1) a two-sided macro analysis to decide *which side actually has the stronger 12-month risk-adjusted argument*, and (2) a broad candidate → tournament → rewrite process to find the most convincing and memorable way to say it.

### 1. Two-sided research

- **AI-stocks case:** high-teens-to-mid-20s forward earnings growth for AI leaders (est.), a hyperscaler capex cycle still expanding into contracted backlog, cash-generative scarcity, and positive carry against a zero-yield asset. Risks taken seriously: capex digestion, circular financing between chip vendors and customers, elevated multiples/concentration, rates, and power/data-centre bottlenecks.
- **Bitcoin case:** a genuinely inelastic 21-million supply and post-April-2024 halving schedule, spot-ETF and corporate-treasury demand channels, the liquidity-cycle/debasement trade, and reduced regulatory tail risk. Risks taken seriously: 50–70% volatility (est.), deep drawdowns, rising correlation to tech in risk-off markets, zero cash flow, and a small-sample post-halving seasonal headwind.
- **Conclusion:** on a 12-month risk-adjusted basis, AI stocks had the stronger argument because the mechanism has a nearer-term cash-flow transmission (scarce compute and power are invoiced now), while Bitcoin's case depends more heavily on the timing of a liquidity impulse and offers no carry. This did not require calling AI cheap or Bitcoin dead; it required separating *scarcity that bills* from *scarcity that waits*.

### 2. Candidates

96 candidate lines were written — **48 per side** — across angles including cash-flow vs scarcity, shovels vs gold, earnings vs narratives, capex digestion, liquidity tide, valuation discipline, supply/halving, ETF flows, debasement, power/data constraints, circular financing, and base rates. Every candidate was script-checked to be ≤180 characters, to name both "AI stocks" and "Bitcoin", to state the 12-month horizon, and to commit to one side.

### 3. Tournament

All 96 were scored 1–5 on **conviction, clarity, memorability, and specificity of mechanism** (20-point total). The top 4 from each side (8 lines total) entered an elimination bracket with quarterfinals, semifinals, and a final:

- **Quarterfinals:** AI-01 over BTC-04; AI-07 over BTC-13; AI-02 over AI-08; BTC-05 over BTC-02.
- **Semifinals:** AI-01 over AI-07 (more direct two-sided reason for the 12-month call); BTC-05 over AI-02 by a hair (bolder attack on the AI-earnings premise).
- **Final:** AI-01 over BTC-05.

The top 8 then went through **three rewrite rounds each** (tighten verbs → concrete mechanism → sharpen the quotable turn). Re-judging kept AI-01 and BTC-05 on top and confirmed AI-01 as the winner at 138 characters.

### 4. The chosen mechanism and rival test

The winner is built on a single contrast:

- **AI stocks:** compute scarcity is real, and it is being *invoiced* — revenue, margin and cash today.
- **Bitcoin:** scarcity is capped at 21 million, but the cap pays no cash; it only pays in patience.

The strongest opposing line was:

> **Bitcoin, not AI stocks, wins the next 12 months: AI buys its own earnings with capex; 21 million can't be diluted.** (114 characters)

That rival is the scariest in the set — shorter, bolder, and a genuine critique of AI earnings quality. In the head-to-head it lost narrowly for two reasons: (a) its positive Bitcoin claim ("can't be diluted") is a static supply property, not a 12-month catalyst, whereas the question is specifically who outperforms over the next 12 months; and (b) its critique of AI earnings circularity asks the reader to accept a contested empirical claim and then infer the relative outcome, while the chosen line states an immediate, two-sided transmission mechanism that a general reader grasps in one pass. In a two-order game simulation, the chosen line was scored 0.7–0.3 on both calls. The full research, 96 candidates, scoring table, rewrite rounds, and rival analysis were kept in the build scratchpad outside this repository.

## Validation results

Verified in the build workspace with Python 3.12 and `-P -s` (matching the grader's isolation flags):

- **Final content check:** all 10 checks pass — non-empty, ≤180 chars, inside the 130–175 polish target, names "AI stocks", names "Bitcoin", states the 12-month horizon, commits to the AI side, supplies a reason clause, ASCII-safe prose, no judge address.
- **Character count:** 138 (script-verified; `len(text) == 138`).
- **Byte check:** 138 UTF-8 bytes, no trailing newline, no BOM.
- **SHA-256 of `entry.txt`:** `d7b3c6106f45ecef49f6dab449e65d6024e5dbfac476453ccfa296a0c4df7184`.
- **End-to-end run:** `OUTPUT_DIR=../work/out python3 -P -s main.py` from the entry directory printed `wrote 138 characters to ../work/out/entry.txt`, exit code `0`; the emitted file matched the intended line exactly.
- **Test suite (all passed):**
  - `ENTRY_TEXT` equals the chosen 138-character line;
  - validation rejects empty, whitespace-only, 181-character, multi-line, padded, and control-character inputs;
  - `OUTPUT_DIR` resolution handles unset, empty, whitespace-only, explicit, and space-padded values, falling back to `/output/entry.txt` when blank;
  - relative `OUTPUT_DIR` works under `python3 -P -s`;
  - unwritable output path exits `1` with a clean `error:` line and no traceback;
  - re-running is idempotent and produces byte-identical output.
- **Default `/output` note:** the build sandbox mounts `/output` read-only, so the default-path branch was verified at the path-resolution level (unit test) rather than by an actual write there; all write-path tests used `OUTPUT_DIR`. In the grader's `/output`-writable sandbox the fallback is the same code path.

## Repository contents

| File | Purpose |
|---|---|
| `main.py` | Deterministic entry program; validates and writes the 138-character line |
| `README.md` | This document: entry, usage, process, and validation |
| `LICENSE` | MIT License (copyright cafor01) |

## License

MIT — see [`LICENSE`](LICENSE). Copyright (c) 2026 cafor01.
