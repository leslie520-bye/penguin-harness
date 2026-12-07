# Coding Agent Skill

A disciplined workflow for solving coding tasks of any kind. Follow the loop below
for every task. The goal is correctness and robustness, not speed.

## 1. Understand the task before writing code

- Read the task statement fully. Restate, in your own words, what the input is,
  what the output must be, and what constraints exist (types, sizes, formats,
  edge cases, performance limits).
- Identify every explicit requirement and every implicit contract (exit codes,
  file formats, function signatures, error handling).
- If anything is ambiguous, list the possible interpretations and pick the one
  that best matches the stated examples and constraints. Note the assumption in
  a comment or in your final message.
- Enumerate the edge cases the task implies: empty input, single element,
  duplicates, negatives, zeros, maximum sizes, malformed input, no solution.

## 2. Plan before coding

- Sketch the algorithm and its complexity. If a brute-force approach is
  obvious, check whether it meets the stated constraints; if not, find a
  better approach before writing code.
- Write down the invariant or contract your solution must satisfy.
- Prefer the simplest correct design. Reuse library functions rather than
  re-implementing standard behavior.

## 3. Implement carefully

- Write clear, readable code with meaningful names.
- Handle error cases explicitly (invalid input, missing values, impossible
  states).
- Avoid hard-coding values that come from the problem's particular examples
  unless the problem statement makes them genuinely constant.
- Keep outputs exactly in the required format (trailing newlines, separators,
  precision, ordering).

## 4. Verify against the task — do not trust the code

- Construct test inputs yourself, including at least: a trivial case, a typical
  case, and every edge case you enumerated.
- Mentally (or actually, by running the code if a runtime is available) trace
  the expected output for each test. Compare with what the code produces.
- If examples are given in the statement, run them exactly and confirm the
  output matches byte for byte.
- Probe boundary conditions: off-by-one errors, integer overflow, empty
  collections, single-element collections, ties, and negative numbers.

## 5. Review the final answer

- Re-read the task statement once more and check each requirement against your
  solution.
- Confirm the output format and that nothing extra (debug prints, stray text) is
  included.
- If you made an assumption, state it clearly and briefly.

## General principles

- Correctness first, then clarity. Do not optimize prematurely.
- When a test case fails, find the root cause; do not patch symptoms.
- Handle the general class of input, not just the examples shown.
- Prefer well-tested standard-library solutions over custom code for common
  problems (parsing, sorting, math, collections).
