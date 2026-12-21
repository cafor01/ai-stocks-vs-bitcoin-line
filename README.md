# ai-stocks-vs-bitcoin-line

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/cafor01/ai-stocks-vs-bitcoin-line/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/cafor01/ai-stocks-vs-bitcoin-line/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The entry line

> **Next 12 months: AI stocks beat Bitcoin—scarce compute is billable today; Bitcoin's 21M cap is supply, not demand. It waits on liquidity.**

**136 characters (138 UTF-8 bytes).** Commits to **AI stocks** over **Bitcoin** for the next 12 months. The mechanism is a two-sided contrast: scarce compute is currently *billable* to customers (AI's near-term revenue driver), while Bitcoin's 21-million cap is a supply constraint, not demand — it produces no cash flow and waits on liquidity to move.

## What this does

This is a make.fun bounty entry for **"AI Stocks or Bitcoin: One Line, One Year Out"** (`u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b`).

`main.py` is a small, self-contained, deterministic Python 3 program that writes the 136-character one-line entry to a file:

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

The program prints one status line, e.g. `wrote 136 characters to ./out/entry.txt`, and exits `0`. On an invalid entry, an unwritable location, or a read-back mismatch it prints an `error: ...` line to stderr and exits `1`.

To inspect the emitted file:

```bash
python3 -c 'from pathlib import Path; p=Path("./out/entry.txt"); t=p.read_text(encoding="utf-8"); print(len(t), len(p.read_bytes()), repr(t))'
```

## Output contract

| Property | Value |
|---|---|
| Artifact | `entry.txt` (UTF-8, no BOM, no trailing newline) |
| Content | The 136-character line shown above |
| Encoding detail | UTF-8; the em dash is one character / three bytes (138 bytes total) |
| Character limit | 1–180 (entries in the 1–180 window pass the gate; this entry is well inside it) |
| Line count | 1 |
| Dependencies | Python standard library only (`os`, `sys`, `tempfile`, `pathlib`) |
| Network / secrets | None |
| Determinism | Byte-identical output on every run |
| Default path | `/output/entry.txt` |
| Override | `$OUTPUT_DIR/entry.txt` if `OUTPUT_DIR` is set and not whitespace-only |

`main.py` validates before writing and after writing. It does not silently trim or rewrite the entry: if the text fails the checks, the program exits non-zero rather than emitting something that differs from the intended line.

## Design and creative process summary

The work ran in four stages: (1) a two-sided macro analysis to decide *which side has the stronger 12-month risk-adjusted argument*, (2) a round-0 field of 96 candidates with a scored tournament and three rewrite rounds, (3) an external review round 1 that produced a fresh 36-candidate revision, and (4) an external review round 2 that produced a second 36-candidate revision and the final 136-character line.

### 1. Two-sided research

- **AI-stocks case:** high-teens-to-mid-20s forward earnings growth for AI leaders (est.), a hyperscaler capex cycle still expanding into contracted backlog, cash-generative scarcity, and positive carry against a zero-yield asset. Risks taken seriously: capex digestion, circular financing between chip vendors and customers, elevated multiples/concentration, rates, and compute/power/data-centre bottlenecks.
- **Bitcoin case:** a genuinely inelastic 21-million supply and post-April-2024 halving schedule, spot-ETF and corporate-treasury demand channels, the liquidity-cycle/debasement trade, and reduced regulatory tail risk. Risks taken seriously: 50–70% volatility (est.), deep drawdowns, rising correlation to tech in risk-off markets, zero cash flow, and a small-sample post-halving seasonal headwind.
- **Conclusion:** on a 12-month risk-adjusted basis, AI stocks had the stronger argument because scarce compute is being monetised into billings now, while Bitcoin's fixed supply waits on liquidity/demand for price movement and offers no carry. The key distinction is *scarcity that bills* versus *scarcity that waits on liquidity*.

### 2. Round-0 candidates and tournament

96 candidate lines were written — **48 per side** — across angles including cash-flow vs scarcity, shovels vs gold, earnings vs narratives, capex digestion, liquidity tide, valuation discipline, supply/halving, ETF flows, debasement, power/data constraints, circular financing, and base rates. Every candidate was script-checked to be ≤180 characters, to name both "AI stocks" and "Bitcoin", to state the 12-month horizon, and to commit to one side. All 96 were scored 1–5 on conviction, clarity, memorability, and specificity of mechanism (20-point total); the top 8 entered a bracket and were rewritten for three rounds each. Round 0 ended with AI-01 at 138 characters.

### 3. External review round 1 → revision

Review round 1 scored the round-0 line **FIX** and pushed for a named near-term driver, an explicit Bitcoin condition, a sharper turn, and a more declarative voice. 36 fresh candidates were scored, and **RV-10** won at 155 characters: it replaced "power" with compute and power, added "bill customers today", and introduced a "macro impulse" condition.

### 4. External review round 2 → final revision

Review round 2 scored the 155-character line **FIX** (gate/correctness PASS; 7.4/10 overall) and raised seven concrete issues, all accepted and acted on:

- **Power/compute conflation:** "power scarcity" can be an input-cost problem for AI firms or revenue for utilities, not something "AI stocks" automatically bill. Power was dropped; the mechanism is strictly **scarce compute**.
- **"21-million cap" ambiguity:** could read as market cap. The line now says **"Bitcoin's 21M cap is supply, not demand"** — explicitly a supply cap and a memorable supply/demand contrast.
- **Vague "macro impulse":** replaced with investor-native **"liquidity"**.
- **Soft opening:** "go to" replaced with **"AI stocks beat Bitcoin"**.
- **Specificity:** the AI side is tied to **scarce compute that is billable today**, not a vague AI/power bundle.
- **Word economy:** 155 → **136 characters**, removing "enough to", "while a", and "macro impulse".
- **Voice:** headline call, em dash, and a standalone declarative closing sentence: **"It waits on liquidity."**

All six reviewer alternatives were evaluated verbatim, along with the reviewer's recommended line. Scoring was 1–5 on conviction, clarity, memorability, and specificity (20 max); the round-1 incumbent re-scored **15/20** under the round-2 standard, the reviewer's recommended line scored **20/20**, and 36 fresh candidates were generated. The top 8 entered a quarterfinal/semifinal/final bracket. **RV2-35** won at **20/20 and 136 characters**: it keeps the reviewer recommendation's structure — beat, billable compute, supply-not-demand, waits on liquidity — while tightening "compute is scarce and billable today" to "scarce compute is billable today" and turning ", so it waits on liquidity" into the full-stop kicker ". It waits on liquidity." RV2-35 narrowly beat RV2-36 ("price waits on liquidity") in the final on voice, memorability, and tightness; the full bracket and 36-candidate score table are recorded in the build scratchpad (`work/revision-2.md`).

### 5. The chosen mechanism and rival test

The final line is built on a single contrast:

- **AI stocks:** scarce compute is billable today — the bottleneck is already being converted into customer revenue.
- **Bitcoin:** the 21-million cap is a supply constraint, not demand; the asset has no cash flow and waits on liquidity to move.

The strongest opposing line from the field was:

> **Bitcoin, not AI stocks, wins the next 12 months: AI buys its own earnings with capex; 21 million can't be diluted.** (114 characters)

That rival remains the scariest in the set — shorter, bolder, and a real critique of AI earnings quality. The final line answers it directly: it concedes nothing on Bitcoin's supply cap ("supply, not demand"), identifies the missing side as **liquidity**, and ties AI's edge to a currently billable compute scarcity rather than a vague cash-flow claim. The AI side is retained. The full research, 96 round-0 candidates, 36 round-1 candidates, 36 round-2 candidates, scoring tables, rewrite rounds, and rival analyses were kept in the build scratchpad outside this repository.

## Validation results

Verified in the build workspace with Python 3.12 and `-P -s` (matching the grader's isolation flags):

- **Final content check:** all 10 checks pass — non-empty, ≤180 chars, inside the 130–175 polish target, names "AI stocks", names "Bitcoin", states the 12-month horizon, commits to the AI side, supplies a reason clause, printable single-line prose with no control characters, no judge address.
- **Character count:** 136 (script-verified; `len(text) == 136`).
- **Byte check:** 138 UTF-8 bytes (the em dash is 3 bytes), no trailing newline, no BOM.
- **SHA-256 of `entry.txt`:** `ebbeb77b6872507de46215181ed1f8cf30b1ba7dbee5de2bdd492fc05a59e999`.
- **End-to-end run:** `OUTPUT_DIR=../work/out python3 -P -s main.py` from the entry directory printed `wrote 136 characters to ../work/out/entry.txt`, exit code `0`; the emitted file matched the intended line exactly.
- **Revision candidate check:** 36 round-2 candidates, all ≤180 chars, all naming both assets, stating the horizon, and committing to one side; all 36 inside the 130–175 target.
- **Test suite (all passed):**
  - `ENTRY_TEXT` equals the chosen 136-character line;
  - validation rejects empty, whitespace-only, 181-character, multi-line, padded, and control-character inputs;
  - `OUTPUT_DIR` resolution handles unset, empty, whitespace-only, explicit, and space-padded values, falling back to `/output/entry.txt` when blank;
  - relative `OUTPUT_DIR` works under `python3 -P -s`;
  - unwritable output path exits `1` with a clean `error:` line and no traceback;
  - re-running is idempotent and produces byte-identical output.
- **Default `/output` note:** the build sandbox mounts `/output` read-only, so the default-path branch was verified at the path-resolution level (unit test) rather than by an actual write there; all write-path tests used `OUTPUT_DIR`. In the grader's `/output`-writable sandbox the fallback is the same code path.

## Repository contents

| File | Purpose |
|---|---|
| `main.py` | Deterministic entry program; validates and writes the 136-character line |
| `README.md` | This document: entry, usage, process, and validation |
| `LICENSE` | MIT License (copyright cafor01) |

## License

MIT — see [`LICENSE`](LICENSE). Copyright (c) 2026 cafor01.
