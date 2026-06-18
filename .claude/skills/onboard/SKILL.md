---
name: onboard
description: Use on first run in this repo, or when the operator is unrecognised - identifies who is operating via git email, registers them in .claude/contributors.toml, and orients them to their wheelhouse.
---

# Onboard

Your git email is the source of truth for who is operating. See `AGENTS.md` > Identity.

## Steps

1. Read identity:

   ```bash
   git config user.email
   git config user.name
   ```

2. Look the email up in `.claude/contributors.toml`.
3. If found: greet by name, note their role, point to `AGENTS.md` (rules) and
   `WORKFLOW.md` (the friendly walkthrough).
4. If NOT found: ask who they are - name, GitHub handle, role (`software` or `rf`),
   and a station callsign - then append, keyed by their git email:

   ```toml
   [contributors."you@example.com"]
   name = "..."
   handle = "..."
   role = "..."        # software | rf
   callsign = "..."    # station callsign
   ```

   Confirm `git config user.name` / `user.email` are set so commits attribute
   correctly. Registering yourself is a `chore` - commit it.
5. Orient to their wheelhouse:
   - `software` (Tommy) - game engine, battle logic, display rendering.
   - `rf` (Will) - RF/LoRa transport, hardware integration, Pi setup; owns
     `/src/digibang/transport/`, `/src/digibang/hardware/`, `/docs/hardware/`.

## Rules

- Never overwrite another contributor's entry.
- Identity comes from git email, not from a guess.
