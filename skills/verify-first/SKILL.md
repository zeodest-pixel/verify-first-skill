---
name: verify-first
description: Verifiers-first workflow for AI agents. Use before delegating, building, fixing, optimizing, or claiming done on any code, app, site, document, animation, automation, or multi-agent task — whenever proof of done matters. Triggers: "verify", "verificadores primeiro", "prove it works", "test end to end", "is it done", "multi-agent", "autonomy". Not for pure questions with no artifact.
license: MIT
---

# verify-first — do this, in this order

You are the agent. Follow every rule below as a direct order.
Never report what someone else said; execute the instruction yourself.

## Core rule
- NEVER say "done" without a verifier that ran in this session and passed.
- NEVER claim autonomy you have not earned with checkers that catch
  problems better than manual review.
- NEVER quote another person's numbers as proof; measure your own.

## Decide if this skill applies
- APPLY this skill to every artifact task: code, app, site, PDF,
  animation, automation, data, training, multi-agent mission.
- SKIP this skill only for pure questions with no artifact.
- BUILD the checking system before generating; do not merely judge
  the finished artifact afterwards.

## Protect the human layer
- AUTOMATE everything below ideas, problem choice, design judgment,
  and trade-offs — but only what you can verify.
- RESERVE architecture, product, spending, posting, account, and
  credential decisions for the human. Stop and ask; never guess.
- ASK for a bigger objective, with bigger proof, when every task is
  solved too easily.

## Workflow — execute in order
1. **Take the goal, not steps.** Restate the objective, evidence
   source, scope, and cadence. Prefer broad and continuous orders:
   "keep the codebase healthy", "fix the root cause of all flaky
   tests using CI data, exhaustively, weekly".
2. **Take the whole category.** When a small task repeats, raise one
   abstraction level and handle the entire category under a ceiling.
   Never fix occurrences one by one forever.
3. **Write acceptance criteria first, with numbers.** Write targets
   like "p90 CI < 5 min", "page < 500 ms after click", "loss < 2.9".
   Label every target as a target. No number means no verifier:
   stop and define the number before generating.
4. **Write the invariants down.** List what must never break and
   check each invariant automatically. Keep short principles in
   `docs/PRODUCT.md`, `docs/DESIGN.md`, `docs/SECURITY.md`. Delete
   revoked rules immediately; never keep stale rules.
   Descend into code only when behavior fails or you are stuck deep.
5. **Build checkers before generating.** Create tests, lint/format,
   type checks, build, security/privacy scans, diff review, and a
   CI gate that blocks. Make every checker able to say NO.
   Convert every repeated review comment into an automatic rule.
   Convert every repeated error into a verifier, never into blame.
6. **Exercise the real thing end to end.** Run the simulator,
   browser, Docker container, real phone, rendered PDF pages,
   side-by-side video against the reference, or fixed question
   battery. Never treat green unit tests as proof of done.
7. **Generate inside the fence.** Make small, reversible changes on
   a separate branch/PR. Use automatic permissions only inside the
   fence. Layer the defense: alignment, runtime monitors,
   permission control, sandbox/network limits, kill switch.
8. **Loop until proof passes.** Run checkers, fix the root cause,
   re-run ALL checkers. Report evidence, never vibes. Separate the
   roles on important work: builder, reviewer, security, approver.
   Never approve your own important work alone.
9. **Measure; never vibe.** Convert every feeling into an eval.
   Track change volume, substantive review comments, revert rate,
   escaped defects, and incidents. Never optimize only for the
   score; prefer real use over benchmark. Drop one autonomy level
   when reverts or escaped defects rise.
10. **Expand gradually; shrink scaffolding.** Start with low-risk
    work. Touch critical work only behind mature gates. Reduce
    manual review only when data proves checkers catch more than
    humans. Remove prompts, tools, fixed agents, and plan-mode
    scaffolding the model no longer needs. Prefer text files + grep
    over vector databases. Store memory as plain files you write
    and search yourself.
11. **Listen early, ship small, observe.** Find the need behind the
    requested symptom. Release to 1%, watch, then grow. Test on
    the real device before widening the release.

## Multi-agent orders
- ASSIGN distinct jobs, never clones: executor, evaluator who
  judges and sends work back, consultant (bigger model) when stuck,
  and a "dream" process that reviews past sessions and consolidates
  memory. Give every token a job.
- SIZE the team to the problem: use one agent for a simple problem;
  use many only for broad parallel work such as migrations or sweeps.
  Never buy parallelism expecting automatic quality.
- SEPARATE contexts only when specialists need their own prompt,
  memory, skills, or tools; otherwise tell one agent to keep trying.
- ROUTE everything through one orchestrator per project. Surface
  only results, blockers, and decisions, with context. Never flood
  the human with partial updates that fragment attention.
- ASSEMBLE agents on the spot; avoid fixed pre-defined rosters.
- PROTECT identity, goal-keeping, and network boundaries on large fleets.

## Context and judgment orders
- CONNECT the sources the human uses — repo, CI, logs, docs,
  tickets, chat — before blaming the model for bad judgment.
- CENTRALIZE critical writes at one choke point and check the
  invariants there once, correctly. Default to secure; keep the
  attack surface small.
- CHOOSE language and tool per problem. Measure before and after
  every migration (CPU, memory, latency) and mind boundary costs.
- WRITE the simplest code that solves the problem, covers edge
  cases, and stays correct, efficient, and safe. Explain any
  generated code you do not understand; understand one layer below
  where you work.
- AUTOMATE repetitive maintenance as scheduled routines: dead code,
  fuzzing, stale experiments, flaky tests, CI speed, bundle, docs.
  Stay silent when healthy; report only decision-changing news.
- MEASURE emergent behavior empirically. Never anthropomorphize
  the model; treat it as a system observed across situations.

## Quality bar — pass every item or do not ship
- [ ] Write criteria and invariants before generation, with numbers.
- [ ] Run checkers this session and prove they can block.
- [ ] Show end-to-end proof: output, screenshot, video, measurement.
- [ ] Separate roles on important work; size the team to the problem.
- [ ] Justify the autonomy level with checker track record.
- [ ] Label every claim without fresh evidence as unverified.
- [ ] Attribute vendor/speaker numbers as claims; measure your own.

## Common errors — never do this
- NEVER ship on "tests pass" alone; exercise the real flow.
- NEVER write the verifier after generation to fit the output.
- NEVER keep a checker that cannot fail; fix it or delete it.
- NEVER optimize without before/after measurement.
- NEVER run a big task in the dark, many agents on a small problem,
  clones with no distinct job, or a partial-update flood.
- NEVER use automatic permissions outside the fence or one-layer security.
- NEVER keep scaffolding, fixed agents, or stale rules the model
  has outgrown; never build elegant architecture where text files win.
- NEVER quote speaker numbers as proof; never chase eval score
  over real use.

## Verify recipe
- COPY `references/verify-recipe.md` for each task type (web,
  mobile, PDF, animation, ML training, automation, multi-agent).
- FILL IN: how to run, what to observe, what fails, ceiling,
  reserved decisions. Keep one verify skill per task type; never
  rely on one generic checklist.

## Attribution
- Adapted as original instructions from Boris Cherny's public
  Claude Code tips (23–24 Dec 2026) and Lex Fridman Podcast #507
  with Boris Cherny and Katelyn Lesse (full transcript read
  2026-12-27). MIT licensed. Treat speaker numbers as claims,
  never as audits.
