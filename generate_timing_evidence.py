#!/usr/bin/env python3
"""
Task 04: Behavioral Timing & 4-State Simulation Reference Script
Reproduces the 18 test vectors from Task 03 / Task 04 (T01-T16 + MISSING_A + INVALID_RESET)
with #5 ns stimulus steps under `timescale 1ns / 1ps.
NOTE: This is a functional/behavioral timing reference model — NOT a physical signoff STA tool.
"""
import csv
import os

def v_not(a):
    return {'0': '1', '1': '0'}.get(a, 'X')

def v_and(a, b):
    if a == '0' or b == '0':
        return '0'
    if a == '1' and b == '1':
        return '1'
    return 'X'

def eval_controller(reset, enable, input_a, input_b):
    r_n = v_not(reset)
    return v_and(v_and(r_n, enable), v_and(input_a, input_b))

def normalize_val(v):
    v = (v or "").strip().upper()
    if v == "":
        return "Z"
    return v

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    practice_path = os.path.join(base_dir, "data", "original", "practice-data.csv")
    synth_path = os.path.join(base_dir, "data", "working", "synthetic-edge-cases.csv")
    out_csv = os.path.join(base_dir, "results", "timing-simulation-results.csv")
    out_log = os.path.join(base_dir, "results", "timing-simulation.log")

    rows = []
    time_ns = 0
    step_ns = 5

    with open(practice_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            time_ns += step_ns
            rst = normalize_val(r["reset"])
            en = normalize_val(r["enable"])
            a = normalize_val(r["input_a"])
            b = normalize_val(r["input_b"])
            exp = normalize_val(r["expected_output"])
            obs = eval_controller(rst, en, a, b)
            status = "PASS" if obs == exp else "FAIL"
            rows.append({
                "time_ns": time_ns,
                "window_ns": f"{time_ns-step_ns}-{time_ns}",
                "case_id": r["case_id"],
                "reset": rst,
                "enable": en,
                "input_a": a,
                "input_b": b,
                "expected": exp,
                "observed": obs,
                "status": status,
                "note": "Supplied practice vector"
            })

    with open(synth_path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            time_ns += step_ns
            rst = normalize_val(r["reset"])
            en = normalize_val(r["enable"])
            a = normalize_val(r["input_a"])
            b = normalize_val(r["input_b"])
            exp = normalize_val(r["expected_output"])
            obs = eval_controller(rst, en, a, b)
            status = "PASS" if obs == exp else "FAIL"
            rows.append({
                "time_ns": time_ns,
                "window_ns": f"{time_ns-step_ns}-{time_ns}",
                "case_id": r["case_id"],
                "reset": rst,
                "enable": en,
                "input_a": a,
                "input_b": b,
                "expected": exp,
                "observed": obs,
                "status": status,
                "note": r.get("note", "Synthetic edge case")
            })

    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "time_ns", "window_ns", "case_id", "reset", "enable", "input_a", "input_b",
            "expected", "observed", "status", "note"
        ])
        writer.writeheader()
        writer.writerows(rows)

    total = len(rows)
    passed = sum(1 for r in rows if r["status"] == "PASS")
    failed = total - passed

    lines = [
        "=== SWYNEX Task 04: Behavioral Timing & 4-State Simulation Log ===",
        "Module: digital_controller (combinational, no clock)",
        "Timescale: 1ns / 1ps | Stimulus step: #5 ns | Total sim window: 0-90 ns",
        "Equation: y = (~reset) & enable & input_a & input_b",
        "Signoff Disclaimer: Behavioral RTL documentation only; NO physical STA/signoff.",
        "-" * 72,
        "time_ns,window_ns,case_id,reset,enable,input_a,input_b,expected,observed,status"
    ]
    for r in rows:
        lines.append(
            f"{r['time_ns']},{r['window_ns']},{r['case_id']},{r['reset']},{r['enable']},"
            f"{r['input_a']},{r['input_b']},{r['expected']},{r['observed']},{r['status']}"
        )
    lines.append("-" * 72)
    lines.append(f"SUMMARY,total={total},passed={passed},failed={failed}")
    lines.append("OVERALL,PASS" if failed == 0 else "OVERALL,FAIL")

    with open(out_log, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print("\n".join(lines))

if __name__ == "__main__":
    main()
