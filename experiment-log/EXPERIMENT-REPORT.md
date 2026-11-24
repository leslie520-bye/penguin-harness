# Reproduction record — RETRACTED (corrected 2026-11-24)

**Status: the results of the 2026-11-21 runs are retracted.** This file replaces the report published on 2026-11-21 and is the only valid description of the material in this directory. The per-session `result.json` files are kept unchanged as raw records; none of their scores is a valid measurement and none should be cited.

## What was wrong

The runs were driven by a script of our own (`runner/orchestrator.mjs` calling `runner/exp_runner.mjs`), not by the plugins inside PenguinHarness. Two faults in how that script was operated and written invalidated the data:

1. **More than one orchestrator instance ran at the same time.** Between 13:49 and 16:07 (UTC+8) on 2026-11-21 several orchestrator processes were started and left running. Each instance ran the chain for its scenarios against the same directories. In six session directories more than one session wrote into the same workspace and the same `log.jsonl`; in five of them the sessions overlapped in time, so the turn numbers in the log restart and interleave.
2. **Answer files were not cleared between runs.** A session directory was reused by every later run in it, and the script did not delete `app/submission/answers/`. Answers left by an earlier session stayed in the workspace, and the scoring step at the end of a run scores whatever is in that directory.

The remaining sessions ran one at a time but under conditions that differ from each other: two service-ticket sessions ran while that scenario's training judge endpoint was returning errors (their scores come from re-scoring the files afterwards), one service-ticket session ran while the judge was being repaired, and three sessions were cut off by the script's 110-turn limit.

## Status of each session directory

"Sessions" counts the distinct sessions that wrote to the directory's `log.jsonl`. Times are UTC+8, 2026-11-21. "baseline" is the run without any Skill package or reflection buffer; the other rows are the Reflexion trial 2 and the DGM generations.

| Scenario | Segment | Sessions | What the record shows |
| --- | --- | --- | --- |
| financial-control | baseline | 5, one after another | The five answer files were last written 14:02–14:03. The session that produced the recorded result ended at 14:06:37 and read an existing answer file at its third turn. |
| financial-control | Reflexion trial 2 | 3, the last two overlapping | Which session wrote which answer file cannot be established. |
| financial-control | DGM H1 | 2, overlapping | The two orchestrator instances reported 1.0 and 0.4375 for their own sessions; the file on disk is the one written last (1.0). Cut off at 110 turns. |
| financial-control | DGM gen 1 | 2, overlapping | Which session produced the file on disk cannot be established. |
| coverage-review | baseline | 2, one after another | Three of the five answer files were written by the earlier (110-turn) session; the recorded session read them at its turns 4–5. |
| coverage-review | Reflexion trial 2 | 1 | Written by that session alone; the baseline it was compared with is the row above. |
| coverage-review | DGM H1 | 2, overlapping | Interleaved. |
| coverage-review | DGM gen 1 | 2, overlapping | Interleaved; cut off at 110 turns. |
| coverage-review | DGM gen 2 | 1 | Written by that session alone; it descends from the two rows above, and the Skill package it was given was overwritten after the run. |
| service-ticket | baseline | 1 | Written by that session alone, with the judge available. |
| service-ticket | Reflexion trial 2 | 1 | Written by that session alone; ran while the judge endpoint returned errors. |
| service-ticket | DGM H1 | 1 | Same as above. |
| service-ticket | DGM gen 1 | 1 | Written by that session alone; cut off at 110 turns, ran while the judge was being repaired. |
| service-ticket | DGM gen 2 | 1 | Written by that session alone; it descends from the rows above. |

No comparison between any two of these numbers is a valid measurement. The one session that ran under stable conditions (service-ticket baseline) has nothing valid to be compared with.

## Other inaccuracies in the 2026-11-21 comments

- **Model.** The comments named the model DeepSeek-V3. The request named `deepseek-chat`, and the API's response reports the model as `deepseek-flash`. We did not verify which model version that is.
- **Turn logs.** The comments said the per-turn tool-call logs were published. They had not been uploaded. They are included now (`runs/<scenario>/<segment>/log.jsonl`).
- **Protocol.** The comments said the runs follow the plugins' SKILL.md protocols. The plugins were not run inside PenguinHarness at all: there is no Target Agent, State snapshot, `scoreboard.yaml` or `experiment.yaml`, although the 2026-11-21 reply had promised `scoreboard.yaml` and `experiment.yaml`. The Reflector and the Modifier were single API calls with prompts written for the script.
- **Session count.** "28 agent sessions" included 14 debugging sessions.

## What this record can be used for

Only to check the account above. `forensic/` holds the two read-only scripts that produced the session table, and `orchestrator-logs/` holds the output of four of the orchestrator instances.

## The Windows portability patch (unchanged)

The experiment machine has no Docker, so the environments ran natively as their READMEs describe, with one patch per scenario group so that `judge_api.py` launches the evaluator script directly instead of through `eval.sh`. Scoring logic was not changed. The patched files are in `patches/`.
