# ai-stocks-vs-bitcoin-line

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/cafor01/ai-stocks-vs-bitcoin-line/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/cafor01/ai-stocks-vs-bitcoin-line/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The entry line

> **Next 12 months go to AI stocks, not Bitcoin: compute and power are scarce enough to bill customers today, while a 21-million cap waits for a macro impulse.**

**155 characters.** Commits to **AI stocks** over **Bitcoin** for the next 12 months. The mechanism has two halves: compute and power are scarce enough for AI-exposed companies to bill customers *today* (scarcity already converted into revenue), while Bitcoin's 21-million cap produces no such cash flow and needs a macro impulse before it can move.

## What this does

This is a make.fun bounty entry for **"AI Stocks or Bitcoin: One Line, One Year Out"** (`u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b`).

`main.py` is a small, self-contained, deterministic Python 3 program that writes the 155-character one-line entry to a file:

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

The program prints one status line, e.g. `wrote 155 characters to ./out/entry.txt`, and exits `0`. On an invalid entry, an unwritable location, or a read-back mismatch it prints an `error: ...` line to stderr and exits `1`.

To inspect the emitted file:

```bash
python3 -c 'from pathlib import Path; p=Path("./out/entry.txt"); t=p.read_text(encoding="utf-8"); print(len(t), repr(t))'
```

## Output contract

| Property | Value |
|---|---|
| Artifact | `entry.txt` (UTF-8, no BOM, no trailing newline) |
| Content | The 155-character line shown above |
| Character limit | 1–180 (entries in the 1–180 window pass the gate; this entry is well inside it) |
| Line count | 1 |
| Dependencies | Python standard library only (`os`, `sys`, `tempfile`, `pathlib`) |
| Network / secrets | None |
| Determinism | Byte-identical output on every run |
| Default path | `/output/entry.txt` |
| Override | `$OUTPUT_DIR/entry.txt` if `OUTPUT_DIR` is set and not whitespace-only |

`main.py` validates before writing and after writing. It does not silently trim or rewrite the entry: if the text fails the checks, the program exits non-zero rather than emitting something that differs from the intended line.

## Design and creative process summary

The work was done in three layers: (1) a two-sided macro analysis to decide *which side has the stronger 12-month risk-adjusted argument*, (2) a broad candidate → tournament → rewrite process to find the most convincing way to say it, and (3) an external review round 1 that led to a fresh 36-candidate revision and a tighter, more concrete final line.

### 1. Two-sided research

- **AI-stocks case:** high-teens-to-mid-20s forward earnings growth for AI leaders (est.), a hyperscaler capex cycle still expanding into contracted backlog, cash-generative scarcity, and positive carry against a zero-yield asset. Risks taken seriously: capex digestion, circular financing between chip vendors and customers, elevated multiples/concentration, rates, and power/data-centre bottlenecks.
- **Bitcoin case:** a genuinely inelastic 21-million supply and post-April-2024 halving schedule, spot-ETF and corporate-treasury demand channels, the liquidity-cycle/debasement trade, and reduced regulatory tail risk. Risks taken seriously: 50–70% volatility (est.), deep drawdowns, rising correlation to tech in risk-off markets, zero cash flow, and a small-sample post-halving seasonal headwind.
- **Conclusion:** on a 12-month risk-adjusted basis, AI stocks had the stronger argument because the mechanism has a nearer-term cash-flow transmission (scarce compute and power are invoiced now), while Bitcoin's case depends more heavily on the timing of a macro/liquidity impulse and offers no carry. This did not require calling AI cheap or Bitcoin dead; it required separating *scarcity that bills* from *scarcity that waits for a catalyst*.

### 2. Round-0 candidates and tournament

96 candidate lines were written — **48 per side** — across angles including cash-flow vs scarcity, shovels vs gold, earnings vs narratives, capex digestion, liquidity tide, valuation discipline, supply/halving, ETF flows, debasement, power/data constraints, circular financing, and base rates. Every candidate was script-checked to be ≤180 characters, to name both "AI stocks" and "Bitcoin", to state the 12-month horizon, and to commit to one side.

All 96 were scored 1–5 on **conviction, clarity, memorability, and specificity of mechanism** (20-point total). The top 4 from each side entered an elimination bracket:

- **Semifinals / final:** AI-01 beat BTC-05 in the final after AI-01 beat AI-07 and BTC-05 beat AI-02.
- The top 8 went through **three rewrite rounds each** (tighten verbs → concrete mechanism → sharpen the quotable turn). Round 0 ended with AI-01 at 138 characters.

### 3. External review round 1 → revision

An external review scored the round-0 line **FIX** and raised four substantive competitiveness points: the "pays in patience" ending was a soft reason, the mechanism lacked a named near-term driver, the cash-flow-vs-scarcity framing was common, and the colon read like an analyst note rather than a confident call. Gate/correctness passed.

Each point was accepted and acted on:

- **Named near-term driver:** compute *and* power scarcity being billed to customers **today** (a priced bottleneck converted into revenue, not generic "cash flow").
- **Complete relative reasoning:** says explicitly what Bitcoin needs — **a macro impulse** — instead of merely asserting AI wins.
- **Sharper turn:** **"a 21-million cap waits for a macro impulse"** replaces the softer "only pays patience."
- **Declarative voice:** **"Next 12 months go to AI stocks, not Bitcoin:"** opens with an active allocation call.
- **Word economy:** 155 characters now carry three concrete facts (compute and power; billing customers today; macro impulse) with no filler.

**36 fresh revised candidates** (more than the requested 20) were generated, including all five reviewer alternatives verbatim and the reviewer's recommended text. Applying the reviewer-calibrated standard, the old line scored **15/20**, the reviewer's recommended line **19/20**, and a refined candidate **RV-10** scored **20/20**:

> **RV-10:** Next 12 months go to AI stocks, not Bitcoin: compute and power are scarce enough to bill customers today, while a 21-million cap waits for a macro impulse. (155)

The 36-candidate table, scores, and quarterfinal/semifinal/final bracket are recorded in the build scratchpad (`work/revision-1.md`). RV-10 keeps both of the reviewer's improvements — the concrete billing transmission and the explicit macro-impulse condition — while replacing "whereas 21 million coins still need a macro impulse to move" with the shorter, more vivid "while a 21-million cap waits for a macro impulse." In the revision bracket RV-10 beat RV-19 (the best invoice-imagery line) in the final, mainly on precision: scarcity is *why* customers can be billed today, whereas "bottlenecks are sending invoices" is a mixed metaphor.

### 4. The chosen mechanism and rival test

The final line is built on a single contrast:

- **AI stocks:** compute and power are scarce enough to bill customers today — scarcity already showing up as revenue.
- **Bitcoin:** the 21-million cap cannot be diluted, but it produces no cash flow and waits for a macro impulse before it can move.

The strongest opposing line from the field was:

> **Bitcoin, not AI stocks, wins the next 12 months: AI buys its own earnings with capex; 21 million can't be diluted.** (114 characters)

That rival is the scariest in the set — shorter, bolder, and a genuine critique of AI earnings quality. The revised line answers its strongest points better than the round-0 line did: it names the actual revenue transmission (billing scarcity today) rather than a generic cash-flow claim, and it explicitly acknowledges Bitcoin's dependency on a macro impulse rather than ending on "patience." Head-to-head, it retains a 0.7–0.3 edge in the two-order game simulation and stays on the AI side. The full research, 96 round-0 candidates, 36 revision candidates, scoring tables, rewrite rounds, and rival analyses were kept in the build scratchpad outside this repository.

## Validation results

Verified in the build workspace with Python 3.12 and `-P -s` (matching the grader's isolation flags):

- **Final content check:** all 10 checks pass — non-empty, ≤180 chars, inside the 130–175 polish target, names "AI stocks", names "Bitcoin", states the 12-month horizon, commits to the AI side, supplies a reason clause, ASCII-safe prose, no judge address.
- **Character count:** 155 (script-verified; `len(text) == 155`).
- **Byte check:** 155 UTF-8 bytes, no trailing newline, no BOM.
- **SHA-256 of `entry.txt`:** `d0f717a868f104ff71f108e5ee61fde3ba7940d5c7a4c30f6d257cf4514c8b53`.
- **End-to-end run:** `OUTPUT_DIR=../work/out python3 -P -s main.py` from the entry directory printed `wrote 155 characters to ../work/out/entry.txt`, exit code `0`; the emitted file matched the intended line exactly.
- **Revision candidate check:** 36 new candidates, all ≤180 chars, all naming both assets, stating the horizon, and committing to one side; 35/36 inside the 130–175 target (RV-05 is 179).
- **Test suite (all passed):**
  - `ENTRY_TEXT` equals the chosen 155-character line;
  - validation rejects empty, whitespace-only, 181-character, multi-line, padded, and control-character inputs;
  - `OUTPUT_DIR` resolution handles unset, empty, whitespace-only, explicit, and space-padded values, falling back to `/output/entry.txt` when blank;
  - relative `OUTPUT_DIR` works under `python3 -P -s`;
  - unwritable output path exits `1` with a clean `error:` line and no traceback;
  - re-running is idempotent and produces byte-identical output.
- **Default `/output` note:** the build sandbox mounts `/output` read-only, so the default-path branch was verified at the path-resolution level (unit test) rather than by an actual write there; all write-path tests used `OUTPUT_DIR`. In the grader's `/output`-writable sandbox the fallback is the same code path.

## Repository contents

| File | Purpose |
|---|---|
| `main.py` | Deterministic entry program; validates and writes the 155-character line |
| `README.md` | This document: entry, usage, process, and validation |
| `LICENSE` | MIT License (copyright cafor01) |

## License

MIT — see [`LICENSE`](LICENSE). Copyright (c) 2026 cafor01.
