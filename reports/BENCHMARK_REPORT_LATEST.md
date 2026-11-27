# Neuromorphic Multiplicity Stress & Scaling Benchmark Report

- **Timestamp**: `2026-11-27T11:04:55.925911+00:00`
- **Final Verdict**: **PASSED**
- **Total Duration**: `278.42 ms`
- **Governing ADR**: `ADR-0001 (Adopt production-grade benchmark test suite)`
- **Toolchain**: `Lean 4 v4.32.2 | LexLean 1.2 | PrismPM 0.5.0 | NumPy 2.5.4`

## Benchmark Results Summary

| ID | Benchmark Suite | Status | Latency | Key Performance Metric |
|---|---|---|---|---|
| `BENCH-01` | Max-Plus Tropical ACS Routing Throughput & Energy Scaling | ✅ PASSED | 43.4 ms | Peak throughput = 37,463,738 ops/sec, Energy ratio = 31.0x vs FP32 |
| `BENCH-02` | Polyhedral Convex Partitioning & Chamber Routing Invariance | ✅ PASSED | 218.4 ms | Throughput = 457,791 vectors/sec, Active chambers = 8/16 |
| `BENCH-03` | Phase Mirror Dissonance (PMD) & RefusalHalt Interlock Scaling | ✅ PASSED | 12.2 ms | Throughput = 81,812,058 transitions/sec, Latency = 0.012 µs/check |
| `BENCH-04` | Prime-Factorized State Space & Goldilocks Field Encoding Density | ✅ PASSED | 1.9 ms | Audited 10,000 profiles, Goldilocks field collisions = 0 |

## Diagnostic Telemetry Breakdown

### BENCH-01: Max-Plus Tropical ACS Routing Throughput & Energy Scaling
- **Verdict**: `PASSED` ✅ PASSED
- **Duration**: `43.39 ms`
- **Key Metric**: Peak throughput = 37,463,738 ops/sec, Energy ratio = 31.0x vs FP32
- **Diagnostic**: Verified tropical ACS scaling across 4 scales up to N=1,000,000; dynamic energy bound <= 0.1 pJ strictly holds.

### BENCH-02: Polyhedral Convex Partitioning & Chamber Routing Invariance
- **Verdict**: `PASSED` ✅ PASSED
- **Duration**: `218.44 ms`
- **Key Metric**: Throughput = 457,791 vectors/sec, Active chambers = 8/16
- **Diagnostic**: Evaluated 100,000 vectors across 16 polyhedral chambers; deterministic routing invariant holds without softmax drift.

### BENCH-03: Phase Mirror Dissonance (PMD) & RefusalHalt Interlock Scaling
- **Verdict**: `PASSED` ✅ PASSED
- **Duration**: `12.22 ms`
- **Key Metric**: Throughput = 81,812,058 transitions/sec, Latency = 0.012 µs/check
- **Diagnostic**: Audited 1,000,000 transitions; zero false negatives (0); instantaneous RefusalHalt fail-closed trigger verified.

### BENCH-04: Prime-Factorized State Space & Goldilocks Field Encoding Density
- **Verdict**: `PASSED` ✅ PASSED
- **Duration**: `1.93 ms`
- **Key Metric**: Audited 10,000 profiles, Goldilocks field collisions = 0
- **Diagnostic**: Tested 10,000 neuron profiles in F_p (p=2^64-2^32+1); zero collisions and zero overflow.
