# How we work - digibang

A living guide to how Tommy and Will collaborate in this repo. It starts light
and tightens as we go. If something here slows us down more than it helps, we
change it - in a PR, naturally.

## 0. First time here (onboarding)

You need **Claude Code** (CLI, the VS Code / JetBrains extension, or Claude Code
desktop / claude.ai/code). Plain claude.ai chat or the regular Claude app will
NOT load this repo's helpers, skills, or gates.

```bash
# 1. install Claude Code (see https://claude.com/claude-code)
# 2. clone
git clone https://github.com/stunglebungus/digibang.git
cd digibang
# 3. set your identity (this is how the repo knows who you are)
git config user.name  "Your Name"
git config user.email "you@example.com"
```

On first open, the repo greets you and - if it doesn't recognise your git email -
asks who you are and registers you in `.claude/contributors.toml`. Your git
email is the source of truth for who's operating, and it's what attributes your
commits.

## 1. Branching (starts light)

- **Now:** small, direct commits to `main` are fine while we bootstrap.
- **Soon (default):** feature branches off `main`, isolated in a git worktree,
  raised as a PR to `main`. The PR is the handover point.
- Will: the agent will walk you through each step, or do it for you if you ask.

Branch names: `type/short-description` (e.g. `feat/battle-engine`,
`fix/xp-overflow`, `docs/creature-spec`).

## 2. Decisions are gated by PR label

Every PR gets exactly one decision label. The label sets how many approvals it
needs to merge. This makes "who needs to weigh in" explicit, and the list of
open PRs becomes each person's action queue.

| Label | Use for | Approvals required | Override |
|-------|---------|--------------------|----------|
| `decision: core` | architecture, scope, security, anything hard to reverse | both Tommy + Will | `override` label + reason |
| `decision: plan` | specs, roadmaps, implementation plans | both Tommy + Will | `override` label + reason |
| `decision: change` | normal feature / code | one (the other person) | n/a |
| `decision: chore` | docs, deps, formatting, trivial | zero (self-merge) | n/a |

Principle: **core and plan decisions involve both of us.** Day-to-day changes
need a second pair of eyes. Chores don't block.

### Override (for core / plan only)

If a both-approve decision must move while one of us is unreachable, add the
`override` label and a comment stating the reason. The merge is allowed but the
override - who and why - is recorded on the PR. Use sparingly; it is visible.

## 3. Your action queue

There's no separate tool - GitHub is the queue:

- **PRs waiting on you:** the "Review requested" filter, plus the decision label
  tells you the stakes.
  `gh pr list --search "review-requested:@me" -R stunglebungus/digibang`
- **Core/plan decisions open:** `gh pr list --label "decision: core" --label "decision: plan"`

## 4. Who owns what (review routing)

See `.github/CODEOWNERS`. Roughly: Tommy owns the game engine, battle logic, and
display rendering; Will owns RF/LoRa transport, hardware integration, and display
drivers. Shared areas (creature design, save data format) default to Tommy as
software lead but both should weigh in.

## 5. Enforcement status

- **Live now:** the labels, this document, and `CODEOWNERS`.
- **Coming once both have joined:** a `decision-gate` GitHub Action that reads the
  PR's label, checks the right approvals (and honours `override`), and reports a
  required status check.
