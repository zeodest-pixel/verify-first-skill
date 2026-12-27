---
name: verify-first
description: Verifiers-first workflow for AI agents, complete edition. Use before delegating, building, fixing, optimizing, or claiming done on any code, app, site, document, animation, automation, or multi-agent task — whenever proof of done matters. Triggers: "verify", "verificadores primeiro", "prove it works", "test end to end", "is it done", "multi-agent", "autonomy". Not for pure questions with no artifact.
license: MIT
---

# verify-first — verificadores primeiro (complete edition)

Core rule: **no verifier, no "done".** Autonomy is earned by checks that
catch problems better than manual review, not by confidence in the model.
Original adaptation of Boris Cherny's public Claude Code tips (Dec 2026
thread) and the full Lex Fridman Podcast #507 conversation with Boris
Cherny and Katelyn Lesse (2h33, read in full 2026-12-27). Numbers cited
by speakers are their claims, not independent audits.

## When to invoke / not for
- Invoke: any artifact task (code, app, site, PDF, animation, automation,
  data, training) where "done" must be proven; any multi-agent mission.
- Not for: pure Q&A, opinions, one-line lookups with no artifact.
- Neighbours: QA/review skills judge the artifact; this skill builds the
  checking system *before* generation and sizes the autonomy to the proof.

## The ladder (why this works)
Programming keeps moving up a layer: circuits, punch cards, assembly,
high-level languages, agents. Each layer was called inefficient and each
opened the field to more people. The human bottleneck moves from typing
to ideas, problem choice, design judgment, and trade-offs. Your job in
this skill: protect that human layer, automate everything below it that
can be verified.

## Workflow
1. **Goal, not steps.** Objective + evidence source + scope + cadence.
   Broad and continuous beats punctual: "keep the codebase healthy",
   "fix root cause of all flaky tests using CI data, exhaustively, weekly".
   Reserve architecture/product/trade-off decisions for the human.
2. **Whole category, not each occurrence.** Repeated small task? Raise one
   abstraction level and hand over the entire category, with a ceiling.
3. **Acceptance criteria first, with numbers.** "p90 CI < 5 min",
   "page < 500 ms after click", "loss < 2.9", "revert rate down".
   No number = no verifier. Targets are targets, label them as such.
4. **Invariants written down.** What must never break, checked
   automatically. Descend into code only when behavior fails or the
   model is stuck deep. Short principles in repo: `docs/PRODUCT.md`,
   `docs/DESIGN.md`, `docs/SECURITY.md` (threat model). Delete revoked
   rules; stale rules are worse than none.
5. **Build checkers before generating.** Tests, lint/format, types,
   build, security/privacy scans, diff review, CI gate that blocks.
   The checker must be able to say NO. Repeated review comment becomes
   an automatic rule; repeated error becomes a verifier, never just blame.
6. **Exercise the real thing end to end.** Simulator, browser, Docker,
   real phone, rendered PDF pages, side-by-side video vs reference,
   fixed question battery for a model. Green unit tests never prove done.
7. **Generate inside the fence.** Small reversible changes, separate
   branch/PR. Automatic permissions only inside the fence; spending,
   posting, deleting, accounts, credentials, private messages always
   need explicit human approval. Defense in layers: training/alignment,
   runtime monitors, permission control, sandbox/network, kill switch.
8. **Loop until proof passes.** Checkers → fix root cause → re-run ALL
   checkers. Report evidence, not vibes. Builder is never sole approver
   of important work: builder, reviewer, security, approver separate.
9. **Measure, do not vibe.** Feelings do not scale; convert them into
   evals. Track change volume, substantive review comments, revert rate,
   escaped defects, incidents. Beware optimizing only for the score:
   real use beats benchmark. Balance laziness vs over-initiative per user.
10. **Expand gradually, shrink scaffolding.** Start low-risk; critical
    work only with mature gates. Reduce manual review only when data
    shows checkers catch more than humans. As models improve, remove
    prompts, tools, fixed agents and plan-mode scaffolding they no
    longer need. Simple beats elegant: text files + grep before vector
    DBs; memory as plain files the agent writes and searches.
11. **Listen early, ship small, observe.** Users ask for the symptom,
    find the need. Release to 1%, watch, grow. Test on the real device.
    If everything is solved easily, the ask is too small: ask bigger,
    with bigger proof attached.

## Multi-agent rules (tokens must have jobs)
- Roles, not clones: executor, evaluator who judges and sends back,
  consultant (bigger model) when stuck, "dream" process that reviews
  past sessions and consolidates memory. Same budget, better result.
- Team size fits problem size: one agent for a simple problem; many
  only for broad parallel work (migrations, sweeps). Parallelism buys
  speed, not automatically quality.
- Separate contexts when specialists need own prompt, memory, skills,
  tools. Otherwise one agent told to keep trying is often equivalent.
- One orchestrator per project; human talks to the orchestrator, not to
  every subagent. Only results, blockers and decisions rise, with
  context. Partial updates that fragment attention are a defect.
- Prefer agents assembled on the spot over fixed pre-defined rosters.
- Identity, goal-keeping and network protections for large fleets.

## Context and principles
- Bad judgment usually means missing context: connect the sources the
  human uses (repo, CI, logs, docs, tickets, chat) before blaming model.
- Centralize critical writes at one choke point where invariants are
  checked once, correctly. Security by default, small attack surface.
- Language/tool is a choice per problem; migration is cheap now, but
  measure before/after (CPU, memory, latency) and mind boundary costs.
- Beautiful code = simplest that solves it, covers edge cases, correct,
  efficient, safe. If you do not understand generated code, ask it to
  explain; understand one layer below where you work.
- Repetitive maintenance becomes scheduled routines: dead code,
  fuzzing, stale experiments, flaky tests, CI speed, bundle, docs.
  Silent when healthy; report only decision-changing news.
- Do not anthropomorphize the model. Measure emergent behavior; treat
  it empirically, like an organism observed across situations.

## Quality bar (PASS)
- Criteria + invariants written before generation, with numbers.
- Checkers exist, ran this session, and can block.
- End-to-end proof shown: output, screenshot, video, measurement.
- Roles separated for important work; team sized to problem.
- Autonomy level justified by checker track record, not enthusiasm.
- Any claim without fresh evidence labelled unverified, never "done".
- Vendor/speaker numbers attributed as claims; your numbers measured.

## Common errors
- "Tests pass, ship it" — unit green is not real flow. Exercise it.
- Verifier written after generation to fit output — theatre.
- Checker that cannot fail — delete or fix it.
- Optimizing without before/after measurement — guessing.
- Big task in the dark; many agents on a small problem; clones with
  no distinct job; partial-update flood fragmenting human attention.
- Automatic permissions outside the fence; one-layer security.
- Keeping scaffolding, fixed agents and stale rules after the model
  outgrew them; elegant architecture where text files would win.
- Quoting speaker numbers as proof; chasing eval score over real use.

## Verify recipe
Copy `references/verify-recipe.md` per task type (web, mobile, PDF,
animation, ML training, automation, multi-agent) and fill: how to run,
what to observe, what fails, ceiling, reserved decisions.
One verify skill per task type beats one generic checklist.

## Sources
- Boris Cherny public thread, 12 Claude Code tips, 23–24 Dec 2026.
- Lex Fridman Podcast #507, Boris Cherny & Katelyn Lesse, full
  transcript read 2026-12-27 (2h33m07s). Original summary/adaptation,
  MIT licensed. Speaker numbers are claims, not audits.
