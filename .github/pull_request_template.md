<!--
  Pick exactly ONE decision label on this PR. The label sets how many approvals
  it needs (see WORKFLOW.md section 2). Tick the matching box below so the
  reviewer knows the stakes at a glance.
-->

## What this does

<!-- One or two sentences. What changes for a user of the repo after this merges? -->

## Decision type

- [ ] `decision: core`  - architecture, scope, security, hard to reverse  (both Tommy + Will approve)
- [ ] `decision: plan`  - specs, roadmaps, implementation plans            (both Tommy + Will approve)
- [ ] `decision: change` - normal feature / code                          (one other person approves)
- [ ] `decision: chore` - docs, deps, formatting, trivial                 (self-merge, zero approvals)

> Override (core/plan only): if this must move while the other is unreachable,
> add the `override` label and a comment with the reason. It is logged.

## Changes

<!-- Bullet the notable changes. Reference files where useful. -->

-

## Testing / evidence

<!-- How did you verify this? Paste command output, screenshots, or "n/a - docs only". -->

-

## Checklist

- [ ] One decision label is set and the matching box above is ticked
- [ ] Tests pass locally (or n/a)
- [ ] No emoji/unicode in code or commit messages (functional glyphs ok in this PR body)
- [ ] Touched a CODEOWNERS area? The owner is requested as reviewer
- [ ] Docs / WORKFLOW updated if behaviour or process changed
