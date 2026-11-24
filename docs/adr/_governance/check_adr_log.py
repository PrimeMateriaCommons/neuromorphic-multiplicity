#!/usr/bin/env python3
"""Conformance checker for the Neuromorphic Multiplicity ADR decision log.

Validates production-grade governance properties:
- Mandatory sections present
- Provenance basis summary matches inline tags ([MEASURED], [MODEL], [FRONTIER])
- Accepted ADR hashes match accepted_hashes.json lockfile
- Links in README.md resolve without dead links

Usage: python3 docs/adr/_governance/check_adr_log.py
Exit code: 0 = conformant, 1 = violations found.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

GOV_DIR = Path(__file__).resolve().parent
ADR_DIR = GOV_DIR.parent
ROOT = ADR_DIR.parent.parent
MANIFEST = GOV_DIR / "accepted_hashes.json"

REQUIRED_SECTIONS = [
    "## Status",
    "## Provenance",
    "## Context and Problem Statement",
    "## Decision Drivers",
    "## Considered Alternatives",
    "## Decision",
    "## Consequences",
    "### Positive",
    "### Negative",
    "### Neutral",
    "## Verification",
    "## Promotion Criteria",
    "## Links",
    "## Supersedes / Superseded by",
]

BASES = ("MEASURED", "MODEL", "FRONTIER")


def field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}: (.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def check() -> list[str]:
    errors: list[str] = []
    files = sorted(ADR_DIR.glob("ADR-*.md"))
    if not files:
        return ["no ADR files found in docs/adr/"]

    accepted_hashes: dict[str, str] = {}
    if MANIFEST.exists():
        try:
            accepted_hashes = json.loads(MANIFEST.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"malformed accepted_hashes.json: {e}")

    for path in files:
        text = path.read_text(encoding="utf-8")
        name = path.name

        for section in REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{name}: missing section {section}")

        body = "\n".join(l for l in text.splitlines() if "Basis summary:" not in l)
        actual = tuple(
            str(len(re.findall(rf"\[{basis}\]", body))) for basis in BASES
        )
        summary_match = re.search(
            r"Basis summary: `MEASURED: (\d+)`, `MODEL: (\d+)`, `FRONTIER: (\d+)`",
            text,
        )
        if not summary_match:
            errors.append(f"{name}: missing or malformed basis summary")
        elif summary_match.groups() != actual:
            errors.append(
                f"{name}: basis summary {summary_match.groups()} != inline {actual}"
            )

        status = field(text, "status")
        if status in ("Accepted", "Deprecated", "Superseded") and name in accepted_hashes:
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            if accepted_hashes[name] != digest:
                errors.append(f"{name}: accepted ADR body changed since manifest lock (got {digest[:8]}..., expected {accepted_hashes[name][:8]}...)")

    for doc in (ROOT / "README.md", ADR_DIR / "README.md"):
        if not doc.exists():
            continue
        for target in re.findall(r"\]\((?:<([^>]+)>|([^)]+\.md))\)", doc.read_text(encoding="utf-8")):
            rel = target[0] or target[1]
            if rel.startswith(("http://", "https://", "#")):
                continue
            if rel.startswith("file://"):
                path_str = rel[7:].split("#")[0].replace("%20", " ")
                resolved = Path(path_str)
            else:
                resolved = (doc.parent / rel).resolve()
            if not resolved.exists():
                errors.append(f"{doc.name}: broken link {rel}")

    return errors


if __name__ == "__main__":
    violations = check()
    for violation in violations:
        print(f"FAIL: {violation}")
    if violations:
        raise SystemExit(1)
    print(f"OK: {len(list(ADR_DIR.glob('ADR-*.md')))} ADRs conformant")
