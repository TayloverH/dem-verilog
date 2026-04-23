# dem-verilog

Dynamic element matching (DEM) RTL for mixed-signal DAC backends, with **Cursor project rules** and a **GitHub Actions** pipeline that regenerates and lints SystemVerilog.

## Contents

- `scripts/generate_dwa_dem.py` — emits a **data-weighted averaging (DWA)** style rotating selector (`dwa_dem`).
- `rtl/` — generated `.sv` checked in for review; CI overwrites in the workflow job to catch drift.
- `.cursor/rules/` — how Cursor should author and extend this codebase.
- `.github/workflows/dem-rtl.yml` — generate + `verilator --lint-only`.

## Local use

```bash
python3 scripts/generate_dwa_dem.py --elements 8 --output rtl/dwa_dem_g8.sv
verilator --lint-only -Wall rtl/dwa_dem_g8.sv
```

## Publishing to GitHub

```bash
cd dem-verilog
git init
git add .
git commit -m "Initial import: DEM Verilog generator and CI"
# create an empty repo on GitHub, then:
git remote add origin https://github.com/<you>/<repo>.git
git branch -M main
git push -u origin main
```

## Cursor

Open this folder in Cursor. Rules in `.cursor/rules/` apply automatically (core project rule always on; RTL rule when editing `rtl/**`).
