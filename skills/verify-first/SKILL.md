---
name: verify-first
description: Verifiers-first workflow for AI coding agents. Use before delegating, building, fixing, optimizing, or claiming done on any code, app, site, document, animation, or automation task — whenever proof of done matters. Triggers: "verify", "verificadores primeiro", "prove it works", "test it end to end", "is it done". Not for pure questions with no artifact.
license: MIT
---

# verify-first — verificadores primeiro

Core rule: **no verifier, no "done".** Autonomy is earned by checks that catch
problems better than manual review, not by confidence in the model. Inspired by
Boris Cherny's public tips on working with Claude Code (Dec 2026); original text.

## When to invoke / not for
- Invoke: any task producing an artifact (code, app, site, PDF, animation,
  automation, data) where "done" must be proven.
- Not for: pure Q&A, opinions, or one-line factual lookups with no artifact.
- Neighbours: QA/review skills judge the artifact; this skill builds the
  checking system *before* generation starts.

## Workflow
1. **Write the goal, not the steps.** Objective + evidence source + scope +
   cadence. Example: "Fix root cause of all flaky tests using CI data,
   exhaustively, weekly." Reserve architecture/product decisions for the human.
2. **Define acceptance criteria first.** Measurable targets with numbers:
   "p90 CI < 5 min", "page loads < 500 ms after click", "loss < 2.9".
   No number = no verifier.
3. **Build the checkers before generating.** Automated tests, lint/format,
   type check, build, security/privacy checks, diff review, CI gate that
   blocks merge on failure. The checker must be able to say NO.
4. **Exercise the real thing end to end.** Run the app in a simulator/browser/
   Docker, open the site on a phone, render every PDF page, watch the video
   side by side with the reference. Green unit tests alone never prove done.
5. **Generate inside the fence.** Small, reversible changes; separate branch/PR.
   Automatic permissions only inside the fence; spending, posting, deleting,
   accounts and credentials always need explicit human approval.
6. **Loop until proof passes.** Run checkers → fix root cause → re-run ALL
   checkers (fixing one spot breaks another). Report evidence, not vibes.
7. **Measure continuously.** Change volume, substantive review comments,
   revert rate, escaped defects. If reverts/defects rise, drop one autonomy
   level and strengthen checkers before scaling again.
8. **Expand gradually.** Start low-risk (tests, mechanical refactors, docs);
   critical code only with mature coverage and gates. Reduce manual review
   only when data shows checkers catch more than humans do.

## Context and principles
- Bad judgment usually means missing context: connect the sources the human
  uses (repo, CI, logs, docs, tickets) before blaming the model.
- Keep short written principles in the repo: `docs/PRODUCT.md`,
  `docs/DESIGN.md`, `docs/SECURITY.md` (threat model). Delete revoked rules;
  stale rules are worse than none.
- Turn repetitive maintenance into scheduled routines: dead code, fuzzing,
  stale experiments, flaky tests, CI speed, bundle size, docs.

## Quality bar (PASS)
- Acceptance criteria written before generation, with numbers.
- Checkers exist, ran in this session, and can block.
- End-to-end proof shown: test output, screenshot, video, or measurement.
- Builder is not the sole approver of important work.
- Any claim without fresh evidence is labelled unverified, never "done".

## Common errors
- "Tests pass, ship it" — unit green ≠ real flow works. Exercise it.
- Verifier written after generation to fit the output — that is theatre.
- Checker that cannot fail (always green) — delete or fix it.
- Optimizing without measuring before/after — that is guessing.
- Big task in the dark — big is fine, unverified is not.
- Quoting vendor numbers as proof — attribute claims, measure your own.

## Verify recipe template
Copy `references/verify-recipe.md` per task type (web, mobile, PDF, animation,
ML training, automation) and fill: how to run, what to observe, what fails.
One verify skill per task type beats one generic checklist.

## Sources
- Boris Cherny public thread on Claude Code workflow, 23–24 Dec 2026,
  summarized in the author's notes; numbers cited there are his claims,
  not independent audits. This skill is an original adaptation, MIT licensed.
