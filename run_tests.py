#!/usr/bin/env python3
"""
Multi-Plane Test Harness Runner & Formal Verification Report Generator for Neuromorphic Multiplicity
Governed by: ADR-0001 (Production-grade test and benchmark harness with automated reporting and CI/CD)
Architecture reference: /run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = REPORTS_DIR / "logs"


class Colors:
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    RESET = "\033[0m"


def run_cmd(cmd: str, cwd: Path = BASE_DIR) -> dict:
    env = os.environ.copy()
    home = os.path.expanduser("~")
    extra_paths = [
        f"{home}/.local/bin",
        f"{home}/.elan/bin",
        f"{home}/.cargo/bin",
        "/usr/local/bin",
        "/usr/bin",
        "/bin",
    ]
    env["PATH"] = ":".join(extra_paths) + ":" + env.get("PATH", "")

    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=str(cwd),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
            timeout=120,
        )
        duration_ms = (time.perf_counter() - t0) * 1000
        return {
            "cmd": cmd,
            "exit_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "duration_ms": round(duration_ms, 2),
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as e:
        duration_ms = (time.perf_counter() - t0) * 1000
        return {
            "cmd": cmd,
            "exit_code": 124,
            "stdout": e.stdout or "",
            "stderr": e.stderr or "Command timed out after 120s",
            "duration_ms": round(duration_ms, 2),
            "timed_out": True,
        }


def main():
    t_global_start = time.perf_counter()
    timestamp = datetime.now(timezone.utc).isoformat()

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 72)
    print("Neuromorphic Multiplicity Production Test Runner (ADR-0001)")
    print(f"Timestamp: {timestamp}")
    print("=" * 72)
    print()

    planes = [
        {
            "id": "PLANE-1",
            "name": "ADR Decision Log Governance Audit",
            "cmd": "python3 docs/adr/_governance/check_adr_log.py",
            "desc": "Validates ADR decision log integrity, epistemic basis counts, and cryptographic lockfile.",
        },
        {
            "id": "PLANE-2",
            "name": "PrismPM Holo Model Check",
            "cmd": "prismpm check",
            "desc": "Checks LexLean 1.2 syntax, facet closure (prism.arch, qual, sec), and verifies model semantics.",
        },
        {
            "id": "PLANE-3",
            "name": "PrismPM Release Build",
            "cmd": "prismpm build",
            "desc": "Compiles the model into an immutable content-addressed Holo OCI artifact.",
        },
        {
            "id": "PLANE-4",
            "name": "Mathematical Invariant Unit Tests",
            "cmd": "python3 tests/test_neuromorphic_invariants.py",
            "desc": "Validates max-plus tropical semiring algebra, mode characterization, and refusal states.",
        },
        {
            "id": "PLANE-5",
            "name": "High-Scale Numerical Stress Benchmark Suite",
            "cmd": "python3 benchmark_neuromorphic_scaling.py",
            "desc": "Executes 4 stress suites covering ACS routing, polyhedral chambers, PMD interlock, and prime state density.",
        },
    ]

    plane_results = []
    all_passed = True

    for p in planes:
        print(f"▶ Running {p['id']}: {p['name']}...")
        res = run_cmd(p["cmd"])
        passed = (res["exit_code"] == 0)
        if not passed:
            all_passed = False

        status_str = f"{Colors.GREEN}PASSED{Colors.RESET}" if passed else f"{Colors.RED}FAILED (exit {res['exit_code']}){Colors.RESET}"
        status_raw = "PASSED" if passed else "FAILED"
        print(f"  [{Colors.BOLD}{'✔' if passed else '✘'}{Colors.RESET}] {res['stdout'].strip().splitlines()[-1] if res['stdout'].strip() else status_raw} ({res['duration_ms']:.1f}ms)")
        print()

        log_file = LOGS_DIR / f"{p['id'].lower()}_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S')}.log"
        with open(log_file, "w", encoding="utf-8") as f:
            f.write(f"=== {p['id']}: {p['name']} ===\n")
            f.write(f"Command: {p['cmd']}\n")
            f.write(f"Exit Code: {res['exit_code']}\n")
            f.write(f"Duration: {res['duration_ms']} ms\n\n")
            f.write("--- STDOUT ---\n")
            f.write(res["stdout"])
            f.write("\n--- STDERR ---\n")
            f.write(res["stderr"])

        summary_line = res["stdout"].strip().splitlines()[-1] if res["stdout"].strip() else ("OK" if passed else "Error")

        plane_results.append({
            "id": p["id"],
            "name": p["name"],
            "cmd": p["cmd"],
            "description": p["desc"],
            "status": status_raw,
            "exit_code": res["exit_code"],
            "duration_ms": res["duration_ms"],
            "summary": summary_line,
            "stdout": res["stdout"],
            "stderr": res["stderr"],
        })

    total_duration_ms = (time.perf_counter() - t_global_start) * 1000
    final_verdict = "PASSED" if all_passed else "FAILED"

    report_data = {
        "timestamp": timestamp,
        "final_verdict": final_verdict,
        "total_duration_ms": round(total_duration_ms, 2),
        "governing_adr": "docs/adr/ADR-0001-production-benchmark-test-suite-and-ci.md",
        "toolchain": "leanprover/lean4:v4.32.2 | LexLean 1.2 | PrismPM 0.5.0",
        "planes": plane_results,
    }

    ts_clean = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    json_path = REPORTS_DIR / f"test_report_{ts_clean}.json"
    latest_json = REPORTS_DIR / "test_report_latest.json"
    md_path = REPORTS_DIR / f"TEST_REPORT_{ts_clean}.md"
    latest_md = REPORTS_DIR / "TEST_REPORT_LATEST.md"

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=2)
    shutil.copyfile(json_path, latest_json)

    md_content = generate_markdown_test_report(report_data)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    shutil.copyfile(md_path, latest_md)

    print("=" * 72)
    print(f"Summary: {sum(1 for p in plane_results if p['status'] == 'PASSED')}/{len(plane_results)} planes verified in {total_duration_ms/1000:.3f}s")
    print(f"Final Verdict: {final_verdict}")
    print(f"Test Telemetry JSON: reports/test_report_latest.json")
    print(f"Test Report MD:      reports/TEST_REPORT_LATEST.md")
    print("=" * 72)

    return 0 if all_passed else 1


def generate_markdown_test_report(data: dict) -> str:
    lines = [
        "# Neuromorphic Multiplicity Verification & Test Execution Report",
        "",
        f"- **Execution Timestamp**: `{data['timestamp']}`",
        f"- **Final Verdict**: **{data['final_verdict']}**",
        f"- **Total Duration**: `{data['total_duration_ms']:.2f} ms`",
        f"- **Governing ADR**: [`{data['governing_adr']}`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/neuromorphic-multiplicity/{data['governing_adr']})",
        f"- **Lean Toolchain**: `{data['toolchain']}`",
        "",
        "## Verification Planes Summary",
        "",
        "| Plane | Name | Status | Duration | Diagnostic / Summary |",
        "|---|---|---|---|---|",
    ]

    for p in data["planes"]:
        status_icon = "✅ PASSED" if p["status"] == "PASSED" else "❌ FAILED"
        lines.append(f"| `{p['id']}` | {p['name']} | {status_icon} | {p['duration_ms']:.1f} ms | {p['summary']} |")

    lines.extend([
        "",
        "## Detailed Plane Diagnostics",
        "",
    ])

    for p in data["planes"]:
        status_icon = "✅ PASSED" if p["status"] == "PASSED" else "❌ FAILED"
        lines.extend([
            f"### {p['id']}: {p['name']}",
            f"- **Verdict**: `{p['status']}` {status_icon}",
            f"- **Duration**: `{p['duration_ms']:.2f} ms`",
            f"- **Command**: `{p['cmd']}`",
            f"- **Summary**: {p['summary']}",
            "```text",
            p["stdout"].strip() if p["stdout"].strip() else "(no stdout)",
            "```",
            "",
        ])

    return "\n".join(lines)


if __name__ == "__main__":
    sys.exit(main())
