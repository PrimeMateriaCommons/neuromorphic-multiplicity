# Engineering Master Plan: Production-Grade Benchmark Test Suite & Automated CI/CD Reporting for Neuromorphic Multiplicity

- **Subsystem Target**: [`/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/neuromorphic-multiplicity`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/neuromorphic-multiplicity)
- **Reference Subsystem**: [`/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3)
- **Governing ADR**: [`ADR-0001: Production-Grade Benchmark Test Suite, Paired Reporting, and CI/CD Governance`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/neuromorphic-multiplicity/docs/adr/ADR-0001-production-benchmark-test-suite-and-ci.md)
- **Toolchains**: Lean 4 (`v4.32.2`), LexLean (`1.2` / `spec: lexlean/project/1`), PrismPM (`0.5.0`), Python (`3.10+`), NumPy (`2.x`)
- **Document ID**: `PLAN-NEUROMORPHIC-BENCHMARK-2026.11`
- **Current Status**: `Draft / Ready for Implementation`

---

## 1. Executive Context & Objective

The **Neuromorphic Multiplicity** router package provides a low-power, deterministic, proof-carrying state machine that formalizes the core tenets of the Multiplicity neuromorphic computing corpus:
1. **Max-Plus Tropical Semiring Algebra**: Add-Compare-Select (ACS) microarchitectural primitives replacing continuous floating-point Multiply-Accumulate (MAC) operators.
2. **Phase Mirror Diagnostic Framework**: Dual-domain monitoring between physical execution (`VisibleEmpirical`) and analytical contractivity bounds (`DualShadow`), triggering fail-closed state freezes (`RefusalHalt`) upon non-contractive divergence.
3. **Number-Theoretic Invariants**: Prime-factorized state spaces $\mathcal{H} = \ell^2(P) \otimes L^2(\mathbb{R}^d) \otimes \mathbb{C}^r$ and Goldilocks prime field arithmetic $\mathbb{F}_p$ ($p = 2^{64} - 2^{32} + 1$).

### Operational Objective
Replicate and extend the industry best-practice testing and benchmarking architecture proven in [`mount/SUBSYSTEMS/kuramoto-protocol-r3`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3):
1. **Multi-Plane Verification Pipeline (`run_tests.py`, `run-tests.sh`)**: Unified 5-plane execution auditing ADR governance, LexLean grammar check, PrismPM Holo compilation, symbolic invariant tests, and numerical stress benchmarks.
2. **High-Scale Stress & Scaling Benchmarks (`benchmark_neuromorphic_scaling.py`)**: 4 production benchmark suites evaluating ACS routing throughput, polyhedral chamber partitioning, Phase Mirror Dissonance (PMD) refusal interlocks, and prime-factorized state encoding density.
3. **Automated Dual-Channel Reporting (`reports/`)**: Paired Human-Readable Markdown reports alongside structured machine-readable JSON telemetry.
4. **Local Fail-Closed Pre-Commit Gate (`.githooks/pre-commit`, `install-hooks.sh`)**: Automated local execution on git commit with automatic telemetry re-staging.
5. **Hermetic CI/CD Workflow (`.github/workflows/verify-test.yml`)**: Continuous multi-plane audit on push/PR with GitHub step summary generation and artifact archival.
6. **Cryptographically Sealed ADR Governance (`docs/adr/`)**: Pinned decision logging verified by automated conformance checks and SHA-256 manifest locking.

---

## 2. Dual-Plane Architecture

```mermaid
flowchart TD
    subgraph Spec["1. Formal Plane (LexLean 1.2 / Lean 4 Kernel)"]
        F1["src/NeuromorphicMultiplicity.lex.tex (Authoring Notation)"]
        F2["proof/NeuromorphicInvariants.lean (Tropical Laws & Refusal Theorems)"]
        F3["Facet Closure (prism.arch, prism.qual, prism.sec)"]
    end

    subgraph Platform["2. Platform Plane (PrismPM 0.5.0)"]
        P1["prismpm check (Semantic ID Validation)"]
        P2["prismpm build (Immutable OCI Holo Packaging)"]
        P3["Production Manifest & Model Graph"]
    end

    subgraph Empirical["3. Empirical Benchmark Plane (benchmark_neuromorphic_scaling.py)"]
        E1["BENCH-01: Tropical ACS Routing & Energy Scaling (N in [10^3, 10^6])"]
        E2["BENCH-02: Polyhedral Convex Partitioning & Chamber Routing (100k vectors)"]
        E3["BENCH-03: Phase Mirror Dissonance & RefusalHalt Interlock (1M transitions)"]
        E4["BENCH-04: Prime-Factorized State Encoding & Goldilocks Field (10k profiles)"]
    end

    subgraph Governance["4. Governance & Continuous Delivery"]
        G1["ADR-0001 (Accepted, SHA-256 Locked)"]
        G2[".githooks/pre-commit (Fail-Closed, Auto-Staging)"]
        G3[".github/workflows/verify-test.yml (Hermetic CI/CD)"]
        G4["reports/ (Paired Markdown & JSON Telemetry)"]
    end

    Spec --> Platform
    Platform --> Empirical
    Empirical --> Governance
```

---

## 3. Five-Plane Verification Pipeline Specification

The unified test runner (`run_tests.py`) will orchestrate five distinct verification planes with microsecond-resolution timing and fail-closed termination:

| Plane | Name | Focus / Scope | Execution Mechanism | Acceptance Criteria |
|---|---|---|---|---|
| `PLANE-1` | **ADR Decision Log Governance Audit** | Decision integrity & link validity | `python3 docs/adr/_governance/check_adr_log.py` | 0 broken links; 100% SHA-256 hash match against `accepted_hashes.json` |
| `PLANE-2` | **PrismPM Holo Model Check** | Grammar, facets, and type semantics | `prismpm check` | Clean exit 0; valid semantic snapshot ID |
| `PLANE-3` | **PrismPM Release Build** | Content-addressed OCI artifact build | `prismpm build` | Clean exit 0; immutable release digest published in `.prism/build/` |
| `PLANE-4` | **Mathematical Invariant Unit Tests** | Symbolic & algebraic invariants | `python3 tests/test_neuromorphic_invariants.py` | 5/5 unit test assertions pass with zero divergence |
| `PLANE-5` | **High-Scale Numerical Stress Benchmarks** | Microarchitectural throughput & scaling | `python3 benchmark_neuromorphic_scaling.py` | 4/4 stress suites pass within latency and stability bounds |

---

## 4. Benchmark Suite Technical Specification

### BENCH-01: Max-Plus Tropical ACS Routing Throughput & Energy Scaling
- **Objective**: Profile vector-matrix tropical scoring $P_i(x) = \max_{j=1..d} (W_{ij} + x_j) + b_i$ across scaling channels $N \in \{10^3, 10^4, 10^5, 10^6\}$ and dimensions $d \in \{16, 64, 256\}$.
- **Invariant**: Tropical addition idempotency $\max(a, a) = a$, commutativity $\max(a, b) = \max(b, a)$, and zero floating-point MAC overhead.
- **Energy Metric**: Validate dynamic energy consumption model invariant of $\le 0.1\,\text{pJ/op}$ (exhibiting $\ge 30\times$ energy reduction over FP32 baseline of $3.1\,\text{pJ/op}$).
- **Threshold**: Throughput $\ge 20,000,000\,\text{evaluations/sec}$ at $N=1,000,000$; zero numerical truncation error.

### BENCH-02: Polyhedral Convex Partitioning & Chamber Routing Invariance
- **Objective**: Evaluate tropical hypersurface decision boundary $V(P)$ and convex polyhedral decision chambers $C_i = \{x \in \mathbb{R}^d : P_i(x) > P_k(x), \forall k \ne i\}$.
- **Invariant**: Local affine-linearity within each chamber; deterministic path selection $E(x) = \text{argmax}_i P_i(x)$ with zero Softmax probability buffer drift.
- **Workload**: $100,000$ synthetic test vectors sampled across boundary and interior regions.
- **Threshold**: Zero chamber boundary oscillation; 100% path determinism.

### BENCH-03: Phase Mirror Dissonance (PMD) & RefusalHalt Interlock Scaling
- **Objective**: Simulate dual-domain monitoring between physical execution (`VisibleEmpirical`) and analytical contractivity bounds (`DualShadow`).
- **Invariant**: State transitions with spectral radius $\rho(W) \le 1.0$ remain admissible; any non-contractive perturbation ($\rho > 1.0$) triggers instantaneous `RefusalHalt`.
- **Workload**: $1,000,000$ simulated state transitions with synthetic spectral drift.
- **Threshold**: Zero false negatives; hardware interlock trip latency $< 1\,\mu\text{s}$; complete state freeze upon refusal.

### BENCH-04: Prime-Factorized Multiplicity State Space & Gödel Encoding Density
- **Objective**: Benchmark discrete prime-indexed state space $\ell^2(P)$ and Goldilocks prime field arithmetic $\mathbb{F}_p$ ($p = 2^{64} - 2^{32} + 1$).
- **Invariant**: Bijective mapping between active firing states and prime power products (Fundamental Theorem of Arithmetic); arithmetic overflow prevention in $\mathbb{F}_p$.
- **Workload**: $10,000$ prime-state profiles with multi-neuron active firing patterns.
- **Threshold**: Bijective recovery of firing profiles without collision; zero modular overflow.

---

## 5. Automated Paired Reporting & Telemetry Schema

Every run of `./run-tests.sh` or `python3 benchmark_neuromorphic_scaling.py` generates paired outputs:
1. **Human-Readable Markdown**:
   - `reports/TEST_REPORT_LATEST.md`: Multi-plane summary table, per-plane stdout/stderr diagnostics, execution durations, and governing ADR references.
   - `reports/BENCHMARK_REPORT_LATEST.md`: Performance tables, throughput rates, energy model validation, and metric threshold verdicts.
2. **Machine-Readable JSON**:
   - `reports/test_report_latest.json`: Schema-versioned plane telemetry, environment stamps, exit codes, and durations.
   - `reports/benchmark_report_latest.json`: Detailed numeric arrays, throughput metrics, and pass/fail booleans.
3. **Historical Timestamps**:
   - Every execution also saves `reports/test_report_<timestamp>.json` and `reports/benchmark_report_<timestamp>.json` for historical trend analysis.

---

## 6. Pre-Commit Quality Gate & CI/CD Protocol

### Local Git Hook (`.githooks/pre-commit`)
1. Executes `./run-tests.sh` locally before finalizing any commit.
2. If any plane fails, the hook aborts the commit immediately (fail-closed).
3. If all 5 planes pass, the hook automatically stages the generated reports (`reports/*.md`, `reports/*.json`) into the pending commit, guaranteeing zero documentation drift.

### GitHub Actions Workflow (`.github/workflows/verify-test.yml`)
1. Installs Lean 4 `v4.32.2`, LexLean `1.2`, and PrismPM `0.5.0`.
2. Runs `./run-tests.sh`.
3. Injects `reports/TEST_REPORT_LATEST.md` directly into `$GITHUB_STEP_SUMMARY`.
4. Uploads the `reports/` directory as a pipeline artifact retained for auditability.

---

## 7. Implementation Roadmap & Milestones

| Milestone | Deliverables | Verification Gate |
|---|---|---|
| **M1: Governance** | `docs/PLAN-...md`, `docs/adr/ADR-0001-...md`, `check_adr_log.py`, `accepted_hashes.json` | `check_adr_log.py` passes |
| **M2: Test Harness** | `tests/test_neuromorphic_invariants.py`, `run_tests.py`, `run-tests.sh` | Planes 1 to 4 execute cleanly |
| **M3: Stress Suite** | `benchmark_neuromorphic_scaling.py` (Suites 1–4) | Plane 5 passes with $> 20\text{M ops/s}$ |
| **M4: CI/CD Hooks** | `.githooks/pre-commit`, `install-hooks.sh`, `.github/workflows/verify-test.yml` | Simulated commit triggers full pipeline |
| **M5: Documentation** | Master `README.md` update with badges, executive summary, state reflection & results | Full system audit & zero dead links |
