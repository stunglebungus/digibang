# Digibang

A LoRa-linked creature battler. Two Pi nodes fight over RF, displayed on 1.3" SSD1306
OLED screens. Digimon-inspired: stats, XP, level-ups, evolution, and a money system
tied to battle outcomes.

Built on top of the `wctd` (willcommtommydevice) LoRa transport library.

## Status

Phase 0A in progress - game engine and battle logic (local, no RF).

## Running

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
```

## Who

- Tommy (@TommyTealu) - software lead: game engine, battle logic, display rendering
- Will (@stunglebungus) - hardware: RF transport, display driver, Pi setup

## Process

See `AGENTS.md` (rules) and `WORKFLOW.md` (walkthrough).
