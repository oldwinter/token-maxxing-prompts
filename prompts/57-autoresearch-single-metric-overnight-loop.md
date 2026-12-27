> 🌐 [简体中文版](../zh-CN/prompts/57-autoresearch-single-metric-overnight-loop.md) · [Back to README](../README.md)

# 57. `autoresearch`: single-metric overnight autonomous Git experiment loop

> Source: [Andrej Karpathy (@karpathy) on X](https://x.com/karpathy/status/2030371219518931079) (Mar 7, 2026 · 11.2M views · 38,484 bookmarks · [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch)) and Shopify CEO [Tobi Lütke (@tobi) on X](https://x.com/tobi/status/2030771823151853938) (Mar 8, 2026 · 801K views · 4,514 bookmarks) & [follow-up](https://x.com/tobi/status/2032212536716578932) ([`davebcn87/pi-autoresearch`](https://github.com/davebcn87/pi-autoresearch)).

Turn any measurable engineering or ML optimization problem into an overnight autonomous research loop: the human iterates a high-level Markdown playbook (`program.md`), while the AI agent owns an isolated Git branch and runs fixed-budget experiments (e.g., 5 minutes each), committing only changes that strictly beat a single objective scalar metric, reverting regressions, logging every hypothesis, and looping indefinitely while you sleep.

**Copy-paste (Drop-in `program.md` / Overnight Loop Prompt):**

```
We are running an autonomous `autoresearch` optimization loop on an isolated Git feature branch.

Setup:
- Strategy & rules file (human-owned, read-only for you): `<program.md>`
- Target implementation file(s) (agent-owned, editable): `<target file or module>`
- Fixed evaluation command & wall-clock budget: `<eval command, max e.g. 5 minutes per run>`
- Single objective scalar metric (strictly optimize): `<metric name & direction, e.g., lower val_bpb, higher eval_score, lower p95_ms>`
- Experiment ledger file: `results.tsv` (columns: `commit`, `metric`, `delta`, `status`, `hypothesis`)

Loop rules (run indefinitely until I stop you or the run budget expires):
1. Establish and record the baseline metric on the clean branch first.
2. Formulate one focused, falsifiable hypothesis at a time—prefer clean architectural, algorithmic, or hyperparameter improvements over brittle hacks.
3. Edit only the allowed implementation file(s), run the fixed-budget evaluation command, and capture the exact scalar metric.
4. Keep or discard strictly by the metric:
   - If the new run strictly improves the best-so-far metric (and passes all correctness invariants), commit the change with a clear summary of the hypothesis and delta, update the best score, and mark `KEEP` in `results.tsv`.
   - If it regresses, ties without simplifying the code, crashes, or exceeds the time budget, `git reset --hard` back to the last kept commit and record `DISCARD` (or `CRASH`) with the lesson learned in `results.tsv`.
5. Never touch the evaluation harness or cheat the metric. Never stop to ask whether to continue—read `results.tsv` to avoid repeating failed ideas and launch the next experiment automatically.
```

**Proven Field Results**

- **Karpathy's reference pattern (`karpathy/autoresearch`)**: Restricts the agent to editing a single `train.py` file under a strict 5-minute GPU training budget measured by `val_bpb`, allowing ~12 experiments per hour (~100 experiments overnight) with zero human supervision.
- **Tobi Lütke's real-world transfer (Mar 8, 2026)**: Applied `autoresearch` to QMD's query-expansion prompt and model tuning overnight—running **37 experiments across 8 hours**, lifting quality score by **+19%** so a **0.8B model beat a 1.6B model**; later extended into general software optimization loops via [`pi-autoresearch`](https://github.com/davebcn87/pi-autoresearch).

**Notes**

- **Why the two-file split works**: Humans stop micro-editing implementation code and instead upgrade `program.md` (the research taste, constraints, and search priors) each morning after reading `results.tsv`.
- **Guarding against reward hacking**: Make the evaluation harness and test fixtures read-only (or verified via checksum in the runner) so the agent cannot inflate the scalar metric by weakening checks.
- Compare with [Prompt 9 (Benchmark optimization loop)](09-benchmark-optimization-loop.md) and [Prompt 40 (10x Win Hunt)](40-10x-win-hunt.md).

**Origin**

- [Andrej Karpathy (@karpathy) on X](https://x.com/karpathy/status/2030371219518931079), Mar 7, 2026 — 11.2M views, 38,484 bookmarks; repo [`karpathy/autoresearch`](https://github.com/karpathy/autoresearch).
- [Tobi Lütke (@tobi) on X](https://x.com/tobi/status/2030771823151853938), Mar 8, 2026 — 801K views, 4,514 bookmarks; follow-up [`2032212536716578932`](https://x.com/tobi/status/2032212536716578932) citing [`davebcn87/pi-autoresearch`](https://github.com/davebcn87/pi-autoresearch).
- Limit: requires a fast, deterministic, low-noise evaluation metric—noisy benchmarks cause the hill-climber to commit statistical luck instead of genuine improvements.
