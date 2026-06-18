# Contributing to digibang

Short version for humans and assistants. The full rules live in `../AGENTS.md`.

## Raising an issue

Pick the matching skeleton in `ISSUE_TEMPLATE/` (decision / bug / feature) and
fill the fields. For a `core` or `plan` decision, include the decision block
(`AGENTS.md` > The decision block) so each assistant can detect it and surface it
to its operator. The `raise-decision` skill builds the whole thing for you.

## Opening a PR

- Branch off `main` (feature branch + worktree) - the `open-gated-pr` skill sets
  this up. Name it `type/short-description`.
- Fill the pull request template: what it does, the ticked decision box, changes,
  testing, checklist.
- Set exactly one decision label. It sets how many approvals you need:
  `core`/`plan` = both, `change` = one, `chore` = self-merge.
  (`AGENTS.md` > Decision gates, including the `preapproved` shortcut.)
- Request the reviewer who owns the touched area (`CODEOWNERS`).

## House style

- No decorative or face emoji. Functional glyphs (ticks, arrows) and `- [ ]`
  checkboxes are fine in issue/PR prose. Code and commit messages stay plain ASCII.
- Commit subjects: short, imperative, `type: summary`.
- DRY, YAGNI, test as you go, commit often.
