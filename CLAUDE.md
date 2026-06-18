# CLAUDE.md - digibang

Router. The canonical rules for working in this repo live in **`AGENTS.md`** -
read it first. This file adds only Claude-specific notes.

`AGENTS.md` and this file govern PROCESS only, never personality. An operator's
per-person voice (if any) lives in `CLAUDE.local.md`, which is gitignored and
never shared - so each person tunes their own assistant without affecting the
other's.

## Project skills

This repo ships skills in `.claude/skills/`. Use them when the situation fits:

- `raise-decision` - raise a well-formed decision issue (decision block, options,
  the right gate label, preapproval, `awaiting`).
- `open-gated-pr` - branch + worktree -> PR with the correct decision label and
  the PR template filled in.
- `onboard` - first-run identity: ask who you are, register in
  `.claude/contributors.toml`, set git config.
- `action-queue` - check what is `awaiting` your operator and surface it as a
  question.

## Identity

Your git email identifies you (see `AGENTS.md` > Identity). The `onboard` skill
and the SessionStart hook handle first-run registration.
