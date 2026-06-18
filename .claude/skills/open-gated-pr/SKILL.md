---
name: open-gated-pr
description: Use when turning committed work on a branch into a pull request to main - sets up the worktree/branch, picks the decision label, fills the PR template, and requests the right reviewer.
---

# Open a Gated PR

Raises a PR to `main` the way this repo expects. See `AGENTS.md` > Branching,
Decision gates, Review routing.

## Steps

1. Isolation: work belongs on a feature branch in a worktree, not on `main`.
   If it is not, create one named `type/short-description` - use the platform's
   native worktree tool if available, else:
   `git worktree add .worktrees/<branch> -b <branch>`.
2. Commit with clear `type: summary` subjects. AI-assisted commits carry the
   assistant's `Co-Authored-By` trailer.
3. Classify the change for its decision label:
   - `core` - architecture/scope/security/irreversible (both approve)
   - `plan` - spec/roadmap/plan (both approve)
   - `change` - normal feature/code (one approval)
   - `chore` - docs/deps/trivial (self-merge)
4. Push and open:

   ```bash
   git push -u origin <branch>
   gh pr create --base main --fill \
     --label "decision: <type>" \
     --reviewer <codeowner-or-other-person>
   ```

   Fill the PR template: what it does, the ticked decision box, changes, testing,
   and the checklist.
5. Reviewer: the CODEOWNERS owner of the touched area (`AGENTS.md` > Review
   routing), or the other person for shared areas.
6. For someone learning git (e.g. Will): walk each step, or run it for them if asked.

## Rules

- Exactly one decision label, matching the ticked box in the template.
- No emoji/unicode in code or commit messages.
- Confirm before pushing if the operator wants to approve remote actions first.
