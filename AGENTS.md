# Agent instructions (Cursor)

This repository is **Cursor-first**: treat `.cursor/rules/` and `.cursor/skills/` as the source of truth for how DEM RTL is produced and reviewed.

## Expectations

1. **DEM** means **dynamic element matching** for DAC / multi-level unit-element selection unless the user says otherwise.
2. Prefer **parameterized, synthesizable** SystemVerilog under `rtl/`. Regenerate from `scripts/` when changing topology or element count.
3. After RTL edits, assume **Verilator `--lint-only`** must pass (see `.github/workflows/dem-rtl.yml`).
4. Keep generated files **deterministic** (stable ordering, fixed header comment with generator version args).

When adding a new DEM variant (DWA, butterfly, random LFSR, etc.), extend the Python generator or add a sibling script and wire it into the workflow.
