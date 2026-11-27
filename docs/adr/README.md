# Architectural Decision Records (ADR) — Neuromorphic Multiplicity

This directory maintains the immutable, append-only architectural decision records for the **Neuromorphic Multiplicity** router subsystem.

## Decision Log Governance

All ADRs in this directory are governed by strict verification criteria enforced by `docs/adr/_governance/check_adr_log.py`:
1. **Mandatory Sections**: Every record must supply complete architectural context, provenance, decision drivers, considered alternatives, decision rationale, consequences, and promotion criteria.
2. **Epistemic Basis Verification**: Every architectural statement is tagged with its empirical basis (`[MEASURED]`, `[MODEL]`, or `[FRONTIER]`), and the header summary count must exactly match the inline tag distribution.
3. **Cryptographic SHA-256 Locking**: Accepted ADRs are cryptographically pinned in `docs/adr/_governance/accepted_hashes.json`. Any unauthorized mutation triggers an immediate governance failure.
4. **Zero Dead Links**: All document cross-references must resolve to valid on-disk targets.

## Register Index

| ADR | Title | Workstream | Gate | Status | Locked SHA-256 Digest |
|---|---|---|---|---|---|
| [**ADR-0001**](file:///run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/neuromorphic-multiplicity/docs/adr/ADR-0001-production-benchmark-test-suite-and-ci.md) | Adopt production-grade benchmark test suite with automated paired reporting and CI/CD integration | A | TRR | `Accepted` | *See accepted_hashes.json* |
