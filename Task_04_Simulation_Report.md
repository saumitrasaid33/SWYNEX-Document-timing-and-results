# Task 04 — Simulation Report: Timing and Results Documentation

**Project:** Digital Controller (Simulated)  
**Program:** SWYNEX VLSI Design Internship — Curriculum V2  
**Design Under Test (DUT):** `digital_controller` (`y = (~reset) & enable & input_a & input_b`)  
**Status:** Behavioral Timing & Waveform Documentation Complete (**No Physical Signoff**)

---

## 1. Purpose & Scope
This report documents the behavioral simulation waveforms, timing assumptions, 4-state validation results, and reproducibility workflow for the Task 04 assignment (*Document timing and results*), continuing directly from the Task 03 digital controller baseline.

> **Important Disclaimer:** All inputs are fictional practice data or clearly labeled synthetic cases. This package documents **ideal zero-delay behavioral RTL simulation only** and explicitly **does not constitute physical signoff** (no synthesis, place-and-route, parasitic extraction, SDF back-annotation, or Static Timing Analysis).

---

## 2. Inputs & Baseline
- **Original Supplied Files (`data/original/`):** `practice-data.csv` (16 records, 6 fields), `data-dictionary.csv`, and `validation-template-original.csv`.
- **RTL & Testbench (`rtl/`, `tb/`):** Reused unchanged from Task 03 (`digital_controller.v`, `tb_digital_controller.v`).
- **Synthetic Edge Cases (`data/working/synthetic-edge-cases.csv`):**
  - `MISSING_A`: Blank `input_a` modeled as high-impedance (`Z`), with `reset=0, enable=1, input_b=1` → expected `X`.
  - `INVALID_RESET`: Unknown `reset=X` violating binary `{0, 1}` input constraint, with `enable=1, input_a=1, input_b=1` → expected `X`.

---

## 3. Timing Assumptions & Boundaries
| Parameter | Value | Basis / Source | Limitation |
|---|---|---|---|
| **Timescale** | `1ns / 1ps` | `tb_digital_controller.v` | Simulator time resolution only |
| **Clock Domain** | None (Combinational) | `digital_controller.v` | No `setup`, `hold`, `Fmax`, skew, or jitter |
| **Stimulus Step** | `#5 ns` per vector | `run_case` task (`0–90 ns` total) | Dwell time for observation, not gate delay |
| **Propagation Delay** | `0 ns` (Ideal RTL) | Behavioral `assign` statement | Real silicon/FPGA cell & net delays omitted |
| **Physical Signoff** | **Not Performed** | Task 04 Brief | Not for tapeout or production use |

---

## 4. Waveform Analysis
See `results/timing-waveform.png` for the full 90 ns annotated waveform across all 18 vectors (`T01`–`T16`, `MISSING_A`, `INVALID_RESET`):
- **0–35 ns (`T01`–`T07`):** `reset=0`, at least one of `enable`, `input_a`, `input_b` is `0` → `y = 0`.
- **35–40 ns (`T08` — Normal Active):** `reset=0, enable=1, input_a=1, input_b=1` → `y = 1`.
- **40–80 ns (`T09`–`T16`):** Active-HIGH `reset=1` dominates all input combinations → `y = 0`.
- **80–85 ns (`MISSING_A` — Missing Input):** `input_a = Z` propagates uncertainty through the AND tree → `y = X`.
- **85–90 ns (`INVALID_RESET` — Constraint Violation):** `reset = X` propagates through `~reset` → `y = X`.

---

## 5. Validation Summary (`data/working/validation-template-completed.csv`)
| Test ID | Case Description | Expected | Observed | Status | Evidence |
|---|---|---|---|---|---|
| `T08` | Normal input (`0,1,1,1` @ `35–40 ns`) | `1` | `1` | **PASS** | `results/timing-simulation.log` (`t=40ns`), `results/timing-waveform.png` |
| `MISSING_A` | Missing/empty `input_a` (`Z` @ `80–85 ns`) | `X` | `X` | **PASS (X-prop verified)** | `results/timing-simulation.log` (`t=85ns`), `results/timing-waveform.png` |
| `INVALID_RESET` | Constraint violation (`reset=X` @ `85–90 ns`) | `X` | `X` | **PASS (X-prop verified)** | `results/timing-simulation.log` (`t=90ns`), `results/timing-waveform.png` |

**Overall Vector Count:** 18/18 matching (`16` supplied practice cases + `2` synthetic edge cases).

---

## 6. Reproducibility Instructions
1. **Run the Python Timing Reference Check:**
   ```bash
   python3 scripts/generate_timing_evidence.py
   ```
2. **Run in Vivado / ModelSim / Icarus Verilog:**
   - Add `rtl/digital_controller.v` (design) and `tb/tb_digital_controller.v` (simulation top).
   - Run Behavioral Simulation for `90 ns` (`Run All`) and verify `SUMMARY,total=18,passed=18,failed=0` and `OVERALL,PASS`.
