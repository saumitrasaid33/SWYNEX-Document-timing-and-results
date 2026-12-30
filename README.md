# Task 04 — Document Timing and Results

**Project:** Digital Controller (Simulated)  
**Internship:** SWYNEX VLSI Design Internship — Curriculum V2  
**Status:** Complete (Behavioral RTL documentation; **no physical signoff**)

## Package Contents
- `docs/Task_04_Simulation_Report.pdf` & `.md` — Main simulation report with waveforms, timing assumptions, validation results, and signoff disclaimer.
- `docs/original-to-output-workflow.md` — End-to-end traceability from supplied inputs to final deliverables.
- `data/original/` — Unmodified supplied CSVs (`practice-data.csv`, `data-dictionary.csv`, `validation-template-original.csv`).
- `data/working/` — Working copy, clearly labeled `synthetic-edge-cases.csv`, and `validation-template-completed.csv`.
- `rtl/digital_controller.v` & `tb/tb_digital_controller.v` — Reused Task 03 combinational DUT and 4-state testbench (`#5 ns` stimulus step).
- `scripts/generate_timing_evidence.py` (`.sh` / `.bat` wrappers) — Reproducible 4-state behavioral timing reference script.
- `results/` — Annotated waveform (`timing-waveform.png`), timing table (`timing-simulation-results.csv`), log (`timing-simulation.log`), and assumptions (`timing-assumptions-summary.csv`).
- `reference_material/` — Supplied Task 04 brief, learning guide, and submission checklist.

## Quick Run
```bash
python3 scripts/generate_timing_evidence.py
```
Expected summary: `SUMMARY,total=18,passed=18,failed=0` / `OVERALL,PASS`.
