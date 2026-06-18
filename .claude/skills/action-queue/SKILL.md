---
name: action-queue
description: Use to check what is waiting on the current operator in this repo - decisions and reviews assigned to them - and surface each as a clear choice without acting on anyone else's behalf.
---

# Action Queue

GitHub is the queue. See `AGENTS.md` > Action queue and The decision block.

## Steps

1. Identify the operator (git email -> handle via `.claude/contributors.toml`).
2. Fetch what awaits them:

   ```bash
   gh issue list --assignee "@me" --state open
   gh pr list --search "review-requested:@me" --state open
   ```

3. For each item, read the decision block. If `awaiting:` names this operator,
   surface it: state the decision, the options, the recommendation, and the gate
   (how many approvals, whether `preapproved`), then ask them to choose or approve.
4. Preapproved decision where they are the picker: their pick is final - act on it
   (comment the choice, proceed). If they want something outside the fenced options,
   it falls back to the normal both-approve gate.
5. Never act on another operator's behalf. Surface only; let them decide.

## Rules

- Read-only until the operator decides.
- Respect the gate: core/plan need both unless `preapproved` fences the choice.
