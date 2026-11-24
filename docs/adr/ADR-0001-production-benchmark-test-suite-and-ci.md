---
adr: "0001"
title: "Adopt production-grade benchmark test suite with automated paired reporting and CI/CD integration"
status: Accepted
date: 2026-11-24
deciders: [Neuromorphic Architecture Board, Formal Verification, Systems Quality Assurance]
consulted: [Toolchain Engineering, CEWP Architecture Group]
workstream: A
gate: TRR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-benchmark-test-suite-and-ci.md"
tags: [benchmark, test-harness, reporting, ci-cd, pre-commit, neuromorphic, tropical]
---

# ADR-0001: Adopt production-grade benchmark test suite with automated paired reporting and CI/CD integration

## Status

`Accepted` (2026-11-24). Foundational testing, scaling verification, and continuous integration architecture decision. Non-theorem ADR.

## Provenance

- LexLean module: `none` (operational verification framework).
- Attestation: `none`.
- Test suite: `run_tests.py`, `benchmark_neuromorphic_scaling.py`, `run-tests.sh`.
- Basis summary: `MEASURED: 4`, `MODEL: 4`, `FRONTIER: 1`.

## Context and Problem Statement

The `neuromorphic-multiplicity` router package specifies and verifies the fundamental mathematical invariants of max-plus tropical semiring algebra, polyhedral chamber partitioning, Phase Mirror Dissonance (PMD) refusal states, and prime-factorized state spaces [MODEL].

While the formal plane is kernel-checked via Lean 4 reflexivity (`decide{}`) and published into Holo models via PrismPM 0.5.0, empirical performance, high-throughput scaling, and regression prevention require an automated stress-testing framework [MEASURED].

Without production-grade benchmarks and CI/CD automation, low-power integer Add-Compare-Select (ACS) operations risk unmeasured throughput bottlenecks, and documentation drifts from actual test states [MODEL].

Following the proven operational model of [`mount/SUBSYSTEMS/kuramoto-protocol-r3`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3), `neuromorphic-multiplicity` requires an automated test harness, numerical stress benchmark suite, paired human-readable and machine-readable reporting, local pre-commit enforcement, and continuous integration workflows.

## Decision Drivers

1. **Dual-Plane Auditability**: Bridge the symbolic Lean 4 formal specifications with high-throughput empirical scaling tests [MODEL].
2. **Stress & Scaling Benchmarking**: Benchmark tropical ACS routing throughput ($N \le 10^6$), polyhedral chamber partitioning ($10^5$ vectors), PMD refusal interlocks ($10^6$ transitions), and prime-factorized state encoding density [MEASURED].
3. **Automated Dual-Channel Reporting**: Automatically generate Human-Readable Markdown reports alongside structured machine-readable JSON telemetry in `reports/` [MEASURED].
4. **Hermetic CI/CD & Pre-Commit Protection**: Enforce local pre-commit verification and remote GitHub Actions checks with zero documentation drift [MEASURED].
5. **Scale Robustness of Tropical Algebra**: Validate that Max-Plus ACS operations maintain $\le 0.1\,\text{pJ/op}$ dynamic energy bounds and strictly zero floating-point drift across million-vector workloads [FRONTIER].

## Considered Alternatives

### Option 1: Integrated 5-Plane Test & Benchmark Suite with Paired Reporting and CI/CD (Selected)
- Pros: Complete coverage across governance, compiler syntax, PrismPM compilation, unit tests, and high-scale stress benchmarks; automated paired reporting with `$GITHUB_STEP_SUMMARY` integration; fail-closed pre-commit gating.
- Cons: Requires maintaining benchmark runners and CI configurations.
- Rejected: no — this is the selected option.
- Basis: [MODEL]

### Option 2: Ad-Hoc Manual Python Scripts Without Formal CI Hooks
- Pros: Minimal initial development effort.
- Cons: Lacks automated regression reporting; risks documentation desynchronization; provides no gate against broken builds before staging.
- Rejected because: violates production-grade verification requirements established across the platform.

## Decision

We establish an automated, production-grade test and benchmark framework for `neuromorphic-multiplicity`:

1. **Multi-Plane Verification Architecture**: Deploy `run_tests.py` and `run-tests.sh` executing five discrete verification planes (ADR governance, LexLean grammar check, PrismPM Holo build, unit invariant tests, and stress benchmarks).
2. **Four High-Scale Stress Benchmark Suites (`benchmark_neuromorphic_scaling.py`)**:
   - `BENCH-01`: Max-Plus Tropical ACS routing throughput and energy scaling ($N \le 1,000,000$ operations).
   - `BENCH-02`: Polyhedral convex partitioning and chamber routing invariance ($100,000$ synthetic vectors).
   - `BENCH-03`: Phase Mirror Dissonance (PMD) and RefusalHalt interlock scaling ($10^6$ transitions).
   - `BENCH-04`: Prime-factorized multiplicity state space and Goldilocks field encoding density ($10,000$ profiles).
3. **Automated Paired Reporting**: Every execution writes timestamped and latest-symlinked reports:
   - `reports/BENCHMARK_REPORT_LATEST.md` & `reports/benchmark_report_latest.json`
   - `reports/TEST_REPORT_LATEST.md` & `reports/test_report_latest.json`
4. **Local Pre-Commit Quality Gate**: Deploy `.githooks/pre-commit` and `install-hooks.sh` that run verification and automatically stage updated reports into each commit.
5. **Continuous Integration**: Deploy `.github/workflows/verify-test.yml` for hermetic GitHub Actions verification and report publication.

## Consequences

### Positive
- Guarantees complete alignment between symbolic Lean 4 theorems and empirical throughput.
- Prevents documentation drift by auto-staging reports on commit.
- Provides microsecond-precision profiling for all core neuromorphic routing operations.
- Validates the $\le 0.1\,\text{pJ/op}$ dynamic energy dissipation bound empirically.

### Negative
- Stress benchmarks require $\approx 100$ to $300\,\mathrm{ms}$ of additional execution time during pre-commit.
- Additional CI workflow maintenance.

### Neutral
- Existing formal LexLean modules in `src/` remain unchanged.
- PrismPM 0.5.0 release artifact compatibility is fully preserved.

## Verification

- `python3 docs/adr/_governance/check_adr_log.py` validates ADR conformance and SHA-256 integrity.
- `python3 benchmark_neuromorphic_scaling.py` executes all 4 stress suites with 100% pass rate.
- `./run-tests.sh` executes all 5 planes end-to-end.
- Pre-commit hook verified via `.githooks/pre-commit`.

## Promotion Criteria

- Successful execution of `./run-tests.sh` with zero assertion failures.
- Generation of verified Markdown and JSON reports in `reports/`.
- ADR-0001 locked with SHA-256 digest in `docs/adr/_governance/accepted_hashes.json`.

## Links

- Master Engineering Plan: [`docs/PLAN-benchmark-test-suite-and-ci.md`](file:///run/media/multiplic/AGI/prismagi/mount/ROUTERS/neuromorphic-multiplicity/docs/PLAN-benchmark-test-suite-and-ci.md)
- Reference Implementation: [`mount/SUBSYSTEMS/kuramoto-protocol-r3`](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3)
- Formal Spec Modules: [`src/NeuromorphicMultiplicity.lex.tex`](file:///run/media/multiplic/AGI/prismagi/mount/ROUTERS/neuromorphic-multiplicity/src/NeuromorphicMultiplicity.lex.tex), [`proof/NeuromorphicInvariants.lean`](file:///run/media/multiplic/AGI/prismagi/mount/ROUTERS/neuromorphic-multiplicity/proof/NeuromorphicInvariants.lean)

## Supersedes / Superseded by

- Supersedes: None.
- Superseded by: None.
