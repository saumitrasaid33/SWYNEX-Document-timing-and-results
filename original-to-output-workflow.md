# Original-to-Output Workflow (Task 04)

1. **Original Inputs (`data/original/`)**
   - `practice-data.csv` (16 records, 6 fields: `case_id`, `reset`, `enable`, `input_a`, `input_b`, `expected_output`).
   - `data-dictionary.csv` (field definitions preserved without modification).
   - `validation-template-original.csv` (blank 3-row template).
2. **Baseline Reuse (from Task 03)**
   - `rtl/digital_controller.v` (`y = (~reset) & enable & input_a & input_b`, combinational, active-HIGH reset).
   - `tb/tb_digital_controller.v` (`#5 ns` stimulus step under `` `timescale 1ns / 1ps ``, case equality `===`).
3. **Working Copies & Synthetic Extensions (`data/working/`)**
   - `practice-data-working-copy.csv` (unaltered copy of original practice input).
   - `synthetic-edge-cases.csv` (clearly labeled `MISSING_A` with blank `input_a` → `Z`, and `INVALID_RESET` with `reset=X`).
4. **Execution & Timing Documentation (`scripts/` → `results/`)**
   - Run `python3 scripts/generate_timing_evidence.py`.
   - Outputs `results/timing-simulation-results.csv`, `results/timing-simulation.log`, `results/timing-assumptions-summary.csv`, and annotated waveform `results/timing-waveform.png`.
5. **Validation Recording (`data/working/validation-template-completed.csv`)**
   - Documents three primary verification cases (`T08` normal active, `MISSING_A` missing input, `INVALID_RESET` constraint violation) with expected vs. observed results and direct evidence paths.
6. **Final Simulation Report (`docs/Task_04_Simulation_Report.pdf` & `.md`)**
   - Consolidates waveforms, timing assumptions, validation evidence, reproducibility instructions, and explicit **no physical signoff** boundaries.
