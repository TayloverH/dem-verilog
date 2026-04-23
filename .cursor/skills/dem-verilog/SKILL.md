---
name: dem-verilog
description: >-
  Generates and extends dynamic element matching (DWA) SystemVerilog for DAC
  unit-element scrambling in the dem-verilog repository. Use when editing
  scripts/generate_dwa_dem.py, rtl/*.sv, DEM algorithms, or CI for Verilator.
---

# DEM Verilog skill

## Quick path

1. Read `scripts/generate_dwa_dem.py` and the newest `rtl/dwa_dem_g*.sv`.
2. Change the **generator**, not hand-edited one-offs, unless fixing a typo or comment.
3. Regenerate: `python3 scripts/generate_dwa_dem.py --elements <N> --output rtl/dwa_dem_g<N>.sv`
4. Lint: `verilator --lint-only -Wall rtl/dwa_dem_g<N>.sv`

## Algorithm (DWA)

- Maintain pointer `ptr` in `0..N-1`.
- Each update with `num_active = m`, enable `m` unit elements as a **cyclic window** starting at `ptr`.
- Advance: `ptr <- (ptr + m) % N` on `update` after applying enables (match documented timing in generated header).

## Adding variants

- Add a new `scripts/generate_<variant>.py` or a `--style` flag with shared emit helpers.
- Extend `.github/workflows/dem-rtl.yml` to generate and lint new outputs.
