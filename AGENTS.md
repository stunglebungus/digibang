# AGENTS.md - digibang

Canonical, tool-agnostic guide for anyone (human or assistant) working in this
repo. These are the authoritative rules. `WORKFLOW.md` is the friendly walkthrough
and defers here for specifics. `CLAUDE.md` is a thin router that points here.

This file governs PROCESS only - never an operator's personality or voice. Your
per-person voice, if any, lives in `CLAUDE.local.md` (gitignored, not shared).

## What this is

A LoRa-linked creature battler inspired by classic Digimon devices. Two Pi nodes
fight over a wireless RF link, displayed on 1.3" SSD1306 OLED screens. Creatures
have stats, levels, evolutions, and a money system tied to battle outcomes.

Build the game engine and battle logic first (no hardware), then layer in the RF
battle protocol over the existing `wctd` LoRa transport, then integrate physical
displays and target the Pi Zero 2W as the compute unit.

## Architecture

```
[ Display (SSD1306) ]
        |
[ Game Engine ]  <->  [ Battle Protocol ]  <->  [ RF Transport (wctd) ]
        |
[ Creature / Save Data ]
```

`wctd` (`willcommtommydevice`) is a pip dependency - it supplies the LoRa
transport layer. Game logic never reaches into `wctd` internals; it calls the
transport interface only.

Phases:
- 0A - game engine: creatures, stats, XP/levelling, evolution, money, battle loop.
         Local only, no RF, runs on any machine.
- 0B - battle protocol: serialise battle state over the RF link; two nodes fight.
- 1  - hardware integration: SSD1306 display driver, Pi Zero 2W target.

## Operators

- Tommy - @TommyTealu - software lead (game engine, battle logic, display rendering).
- Will - @stunglebungus - hardware / RF (transport integration, display driver, Pi setup).

Both drive assistants. Repo artifacts are written agent-first: skeletons and
machine-readable blocks an assistant can read and fill, not browser-only forms.

## Branching

- Bootstrap: small direct commits to `main` are fine while we set up.
- Default: feature branch off `main`, isolated in a git worktree, raised as a PR.
  The PR is the handover point.
- Names: `type/short-description` (e.g. `feat/battle-engine`, `fix/xp-overflow`).

## Decision gates

Every PR (and every decision issue) gets exactly one decision label. The label
sets how many approvals it needs. This makes "who must weigh in" explicit and
turns the open list into each person's action queue.

| Label | Use for | Approvals | Override |
|-------|---------|-----------|----------|
| `decision: core` | architecture, scope, security, hard to reverse | both | `override` label + reason |
| `decision: plan` | specs, roadmaps, implementation plans | both | `override` label + reason |
| `decision: change` | normal feature / code | one (the other person) | n/a |
| `decision: chore` | docs, deps, formatting, trivial | zero (self-merge) | n/a |

Principle: core and plan involve both of us; day-to-day changes need a second
pair of eyes; chores do not block.

### Override (core / plan only)

If a both-approve decision must move while one of us is unreachable, add the
`override` label and a comment stating the reason. The merge is allowed and the
override is recorded on the PR. Unilateral and after the fact - use sparingly.

### Preapproval (the consensual opposite of override)

When a both-approve decision is really "any of these few options is fine - you
pick", the person raising it can preapprove a fenced set instead of doing a
round-trip:

1. List up to 3 acceptable options in the body.
2. Add the `preapproved` label and a `Preapproved by: @you` line.
3. The other person picks one from the set and proceeds. Their pick is final;
   no second approval needed.

Rules: either of us can grant it (symmetric); it covers ONLY the listed options
(anything outside falls back to the normal both-approve gate); revocable until
the other person acts. Preapproval is forward-looking and consensual; override
is retroactive and unilateral.

## The decision block (machine-readable)

Every decision issue/PR carries this fenced block so any assistant can detect a
pending decision, see who must act, and surface it to its human. Keep it near
the top of the body.

```yaml
# decision
type: core              # core | plan
awaiting: "@handle"     # whose action we are waiting on (owner of the next move)
preapproved_by: "@handle"  # who preapproved all options; omit if not preapproved
options:                # omit for a yes/no approval rather than a choice
  A: "short label"
  B: "short label"
recommendation: "A"     # optional
```

Assistant rule: when scanning open issues/PRs, key off `awaiting:`. If it names
your operator, surface the decision to them (e.g. as a question). We never
configure the other person's assistant - we just make the data parseable so
each assistant can do the right thing on its own side.

## Action queue

GitHub is the queue - no separate tool. The person who must act next is set as
the issue assignee, and the decision block's `awaiting:` mirrors that assignee.

- Awaiting you: `gh issue list --assignee "@me"` and
  `gh pr list --search "review-requested:@me"`.
- Open core/plan: `gh pr list --label "decision: core" --label "decision: plan"`.

## Raising issues and PRs

Use the templates in `.github/`. Pick the matching issue skeleton, set one
decision label, fill the fields. For decisions, include the block above. See
`.github/CONTRIBUTING.md` for the short how-to.

## Review routing

See `.github/CODEOWNERS`. The owner of a touched area is the natural reviewer
for `change` PRs there. Roughly: Tommy owns game engine and rendering, Will
owns RF transport and hardware integration.

Codex auto-reviews every PR. Treat its findings as advisory signal for the human
reviewer, never a merge gate. Decision labels remain the sole merge authority.

## Identity

Your git email is the source of truth for who is operating and what attributes
your commits. On first run the repo asks who you are if it does not recognise
your email, and registers you in `.claude/contributors.toml`.

## Running

```bash
python -m pip install -e ".[dev]"   # install
python -m pytest -v                  # tests
python examples/battle_demo.py       # local battle demo (no RF)
```

## Conventions

### Code

- Python 3.11+. Keep the RF transport seam clean - game logic calls `wctd`
  transport interface only, never hardware internals.
- Small, single-purpose modules and functions; type hints on public signatures.
- Naming: `snake_case` modules/functions, `PascalCase` classes.
- DRY, YAGNI, frequent commits.
- No decorative or face emoji anywhere. Functional glyphs (ticks, crosses,
  arrows) and GitHub `- [ ]` checkboxes are fine in issue/PR prose. Code and
  commit messages stay plain ASCII.

### Comments and readability

The bar: a smart person new to the project can read the code and understand both
what it does and why, without an assistant to explain it.

- Every module opens with a short docstring: what this file is and where it sits.
- Every public class and function gets a docstring: what it does, inputs/outputs,
  and WHY it exists.
- Add inline comments wherever a line's intent is not obvious.
- `docs/annotated_example.py` is the worked reference when it exists.

### Testing

- TDD: test-first for new behaviour.
- `pytest`; tests in `tests/` mirror the module name.
- Run `python -m pytest -v` locally before raising a PR.

### Commits

- Subjects: short, imperative, `type: summary` (e.g. `feat: add Creature`).
- AI-assisted commits end with a short trailer: `Assistant: <model> <context> <env>`.

### CI

- Intentionally deferred. Tests run locally and must be green before a PR.

## Project skills

This repo ships skills in `.claude/skills/`. An assistant should use them:

- `raise-decision` - raise a well-formed decision issue (block, options, gate,
  preapproval, `awaiting`).
- `open-gated-pr` - branch + worktree -> PR with the right label and template.
- `onboard` - first-run identity: who are you, register, set git config.
- `action-queue` - check what is awaiting your operator and surface it.
