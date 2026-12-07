# Coding Agent Skill

A general-purpose skill for solving coding tasks reliably. The agent must understand the task, plan, implement, and verify before finishing.

## Core workflow

1. **Parse the task fully.** Identify every requirement, constraint, input format, output format, and acceptance criterion. Restate the goal in your own words internally before coding.
2. **Plan before writing code.** Note edge cases (empty input, single element, duplicates, negatives, large sizes, malformed input, boundary values). Decide the algorithm and complexity up front.
3. **Implement cleanly.** Prefer correct, readable code over clever tricks. Handle errors explicitly. Keep functions small and named meaningfully.
4. **Verify.** Trace the code against each stated requirement and against your listed edge cases. Run or mentally simulate at least one non-trivial example. Check output format exactly matches the specification.
5. **Self-review.** Re-read the final answer. Confirm nothing was skipped, no placeholder code remains, and all imports/definitions exist.

## Robustness rules

- Never hardcode outputs for specific inputs; generalize to the whole input space.
- When a problem has hidden tests, prioritize correctness over speed, then optimize if needed.
- Match exact expected formatting (whitespace, types, return vs print, casing) when specified.
- If ambiguous, choose the interpretation most consistent with all stated constraints, and document the assumption in a brief comment.
- Do not omit required files, functions, classes, or entry points.

## Answer discipline

- Produce a complete, runnable solution.
- Do not leave TODOs, truncations, or "..." in code.
- Keep the explanation short and focus effort on correctness.

## Checklist before submitting

- [ ] All requirements addressed
- [ ] Edge cases considered
- [ ] Code is complete and runnable
- [ ] Output format matches spec
- [ ] Solution is general, not special-cased
