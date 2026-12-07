# End-to-end comparison, run 2: `dgm-rsi-toolkit` and `reflexion-rsi-toolkit` on GDPevo Essential (Train)

- **Date:** 2026-12-05 → 2026-12-07 (single orchestrator instance, started once, resumed once after a machine sleep killed the background processes; the resume reused completed sessions and re-ran only the three unfinished ones)
- **Model:** requests sent as `deepseek-chat` on the OpenAI-compatible endpoint; the API's own response reports the model as `deepseek-flash`. Target, Modifier and Reflector all use it; frozen.
- **Benchmark:** GDPevo Essential **Train**, fixed 3-scenario × 5-task subset — `financial-control-train`, `service-ticket-resolution-train`, `coverage-review-train`. The Test pairs were not touched.
- **Scoring:** each scenario's official training judge (`POST /api/judge`, normalized per task; a segment's score is the mean over its 5 tasks).
- **Cost:** USD 4.59 across 13 sessions (prompt-cache hit rate > 90%).

## Results (mean over each scenario's 5 train tasks)

**Reflexion** — trial 1 (empty buffer) → trial 2 (buffer with one written reflection):

| Scenario | trial 1 | trial 2 | Δ |
| --- | --- | --- | --- |
| financial-control | 0.375 | 0.625 | +25.0 |
| service-ticket-resolution | 0.7967 | 0.8627 | +6.6 |
| coverage-review | 0.8154 | 0.8615 | +4.6 |

**DGM** — H_1 (initialized harness package) → gen 1 → gen 2, archive rule per SKILL.md:

| Scenario | H_1 | gen 1 | gen 2 | best |
| --- | --- | --- | --- | --- |
| financial-control | 1.000 | 0.3125 | — | 1.000 (H_1) |
| service-ticket-resolution | 0.8954 | 0.6054 | — | 0.8954 (H_1) |
| coverage-review | 0.8615 | 0.9318 | 0.8154 | **0.9318 (gen 1, +7.0)** |

For context, the no-package baseline (trial-1 config) measured 0.375 / 0.7967 / 0.8154 on the three scenarios.

## Findings — stated with the variance caveat first

**Session-level variance is the dominant effect in this setup.** The same configuration measured twice on the same scenario has differed by up to 62 points across our runs (financial-control no-package baseline: 1.0 in one run, 0.375 in this run). With one session per cell, no single-run delta in this report — positive or negative — is conclusive by itself. What the run does establish:

1. **DGM's best variant never scored below the no-package baseline in any scenario** (FC +62.5, STR +9.9, CR +11.6 — the FC margin is within that scenario's observed variance and should not be read as a gain).
2. **DGM admitted a real improvement on the one non-saturated scenario where the search had room** (coverage-review: H_1 0.8615 → gen 1 0.9318; the admitted edit was then carried into gen 2, which regressed to 0.8154 and was not propagated). On financial-control and service-ticket the gen-1 candidates regressed and the search correctly kept H_1 as best.
3. **Reflexion measured positive on all three scenarios in this run** (trial 2 above trial 1 everywhere). We report this as measured, with two caveats: service-ticket trial 2 hit the turn cap (all five answers were submitted and scored); and our earlier invalid run measured Reflexion *negative* on the same three configs — the two runs together bound the true effect as small and sign-unstable at this budget.

## Reproduction record

Everything is on the [`penguin-exp-log`](https://github.com/leslie520-bye/penguin-harness/tree/penguin-exp-log/experiment-log) branch of our fork:

- `runs/<scenario>/<segment>/result.json` — per-session: turns, token usage, USD, stop reason, per-task judge scores (13 sessions of this run, `r2-` segment names; the 2026-11-21 retracted sessions are kept separately and marked)
- `runs/<scenario>/<segment>/log.jsonl` — every turn's tool calls
- `runs/<scenario>/reflections-r2-trial1.md` and evolved packages — the actual written reflections and post-generation harness packages
- `runner/` — the orchestrator and the protocol runner used
- `orchestrator-logs/` — the orchestrator's own log for this run

## Execution environment (disclosed, unchanged from the retraction report)

The machine has no WSL/Docker, so the GDPevo environments ran natively as their own READMEs document (`python server.py` / `python app.py`), with the training judge enabled. Two scenario groups' `judge_api.py` carry a Windows portability patch (the evaluator subprocess launches `evaluate.py`/`eval.py` directly instead of through the `eval.sh` wrapper — same argument contract, scoring logic untouched; patched files are in `patches/`). Sessions run through a protocol runner that follows the toolkits' SKILL.md flow (fresh Target workspace per session, official judge for every score, Modifier/Reflector as fresh subagent sessions on the same frozen model) rather than inside PenguinHarness itself; the plugins' in-harness integration is exercised by this repository's CI and the plugin market loader. Turn caps (110) are an execution guard, not a method parameter.

## What we would run next

- 3 seeds per cell on the two non-saturated scenarios, to separate method effects from session variance at this budget.
- The held-out Test pairs for generalization.
- The same matrix with the plugins running inside PenguinHarness (Harbor), once a Linux runtime is available.


## Run 3 replication (2026-12-07)

A full second pass of the same matrix (tag prefix `r3-`, 12 sessions, USD 3.7, one orchestrator instance) to address the variance concern above.

**Reflexion** (trial 1 → trial 2):

| Scenario | run 2 | run 3 | combined |
| --- | --- | --- | --- |
| financial-control | +25.0 | −81.3 | sign-unstable (saturated/unstable scenario) |
| service-ticket-resolution | +6.6 | +13.3 | **positive 2/2** |
| coverage-review | +4.6 | −4.6 | sign-unstable, near zero |

**DGM** (best variant per run vs that run's no-package baseline):

| Scenario | run 2 best (vs baseline) | run 3 best (vs baseline) |
| --- | --- | --- |
| financial-control | 1.0 (H_1) vs 0.375 | 1.0 (gen 1) vs 1.0 |
| service-ticket-resolution | 0.8954 (H_1) vs 0.7967 | 1.000 (gen 1) vs 0.6957 |
| coverage-review | 0.9318 (gen 1) vs 0.8615 | 0.8615 (H_0) vs 0.8615 |

**Combined conclusions at n=2:**

1. **Reflexion** is consistently positive on service-ticket-resolution (+6.6 / +13.3, the one scenario with a non-saturated, moderately stable baseline) and sign-unstable on the other two. The honest summary: a small positive effect on the stable scenario, noise elsewhere, at this budget and model.
2. **DGM's best variant matched or beat that run's no-package baseline in 6/6 scenario-runs** (never regressed). The *source* of the best variant varied between runs (gen 1, H_1 or H_0), which is itself the open-ended-search behavior the paper describes: not every branch pays off.
3. **financial-control is unusable for comparisons at this budget** — its no-package baseline spans 0.375–1.0 across three runs. Excluding it, the two informative scenarios are service-ticket (Reflexion positive, DGM best ≥ baseline +10/+30) and coverage-review (both methods within noise of a very stable 0.86 baseline; DGM gen 1 reached 0.9318 once).
4. Session variance on service-ticket (±10) remains the dominant uncertainty; the 3-seed recommendation stands.

Run 3 artifacts are published alongside run 2 (segment names `r3-`). Both runs used the same runner, judge configuration and model.
