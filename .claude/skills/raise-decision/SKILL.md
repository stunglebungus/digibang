---
name: raise-decision
description: Use when raising a core or plan decision in this repo - produces a well-formed decision issue with the machine-readable decision block, options, the right gate label, optional preapproval, and the awaiting assignee.
---

# Raise a Decision

Use when something needs sign-off before it proceeds: architecture, scope,
security -> `core`; specs, roadmaps, plans -> `plan`. (A `change` or `chore`
does not need a decision issue - it goes straight to a PR with that label.)
See `AGENTS.md` > Decision gates.

## Steps

1. Classify: `core` or `plan`.
2. Gather:
   - What is being decided, in one or two sentences, and why now.
   - If it is a choice: the realistic options (up to ~3) with trade-offs, and your
     recommendation.
3. Preapproval: ask the operator - "preapprove all options so the other person can
   just pick?" If yes, add the `preapproved` label and a `Preapproved by: @operator`
   line. (`AGENTS.md` > Preapproval.)
4. Who acts next? That person is `awaiting` AND the issue assignee.
5. Compose the body - lead with the decision block, then the prose:

   ```yaml
   # decision
   type: core
   awaiting: "@stunglebungus"
   preapproved_by: "@TommyTealu"   # omit if not preapproved
   options:
     A: "..."
     B: "..."
   recommendation: "A"
   ```

6. Create it:

   ```bash
   gh issue create \
     --title "[decision] <short title>" \
     --label "decision: core" \
     --assignee <awaiting-handle> \
     --body-file <body.md>
   # add --label "preapproved" when preapproved
   ```

7. Report the issue link back to the operator.

## Rules

- One decision label only.
- core/plan = both approve, unless `preapproved` fences the choice.
- Keep prose plain; functional glyphs ok, no decorative emoji.
- Confirm with the operator before creating if they have asked to approve remote
  actions first.
