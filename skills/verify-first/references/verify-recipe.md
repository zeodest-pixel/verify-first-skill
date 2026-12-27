# Verify recipes

Read only the section you need. Each gives: how to run, what to observe,
what counts as failure.

## Contents
Web · Mobile · Game · CLI/API · PDF/documents · Animation/video ·
Data · ML training · Automation · Multi-agent · Project verify skill

## Web
- Run: start the server, open a real or headless browser, do the user's flow.
- Observe: screenshots at phone and desktop widths, console, network.
- Fail: console error, broken layout, dead button, lost state on reload.

## Mobile
- Run: simulator, then a real device before wide release.
- Observe: full flow, rotation, offline, app restart.
- Fail: crash, clipped UI, data lost.

## Game
- Run: play start to lose/win, then restart.
- Observe: controls (touch too if on phone), collisions, score, frame rate.
- Fail: stuck state, unwinnable level, script errors in the log.

## CLI/API
- Run: the real command or request, valid and invalid input.
- Observe: exit code or status, output, side effects.
- Fail: success code on failure, partial write, secret in the logs.

## PDF/documents
- Run: render every page to images and look at them.
- Observe: overflow, fonts, page breaks, totals, links, names.
- Fail: cut text, blank page, figure that disagrees with the source.

## Animation/video
- Run: render and view frames, side by side with the reference if any.
- Observe: timing, first and last frame, loop seam.
- Fail: jumps, missing assets, wrong duration.

## Data
- Run: the pipeline on a sample, then on the full set.
- Observe: row counts in and out, nulls, duplicates, totals reconciled.
- Fail: unexplained row loss or changed totals.

## ML training
- Run: overfit a tiny batch first; hold out data never used in training.
- Observe: train and validation loss, fixed prompt set, checkpoint reload.
- Fail: loss not falling, resume does not restore state, leaked test data.

## Automation
- Run: dry run, then one real item.
- Observe: logs, what changed, behavior on the second run.
- Fail: duplicates on rerun, silent failure, no way to stop it.

## Multi-agent
- Run: compare against a single agent on the same task and budget.
- Observe: quality, time, tokens, conflicting edits.
- Fail: no gain over one agent.

## Project verify skill
For a repo you will revisit, offer to save `.claude/skills/verify/SKILL.md`:

```markdown
---
name: verify
description: Test changes in <project> end to end. Use before saying a change works.
---
Start: <command>
Exercise: <main flows>
Try to break: <edge cases>
Pass means: <observable results>
Never do without asking: <actions>
```
