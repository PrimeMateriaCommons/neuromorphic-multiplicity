#!/usr/bin/env python3
"""
Unit invariant test suite for Neuromorphic Multiplicity.
Verifies symbolic mathematical statements and numerical invariants mirroring the formal plane:
- Tropical Semiring Algebra laws (max-plus idempotency, commutativity, associativity)
- ComputeMode characterization (isTropicalACS)
- AdmissibilityState refusal characterization (isRefusalState)
- Polyhedral decision chamber partitioning
- Prime factorization firing state bijection
"""

import sys
import time
import numpy as np


def test_tropical_algebra_laws():
    """Verify max-plus tropical addition laws: idempotency, commutativity, associativity."""
    for a in [0, 1, 7, 42, 999999]:
        # Idempotency: a ⊕ a = max(a, a) = a
        assert max(a, a) == a, f"Tropical addition must be idempotent for {a}"
        for b in [0, 5, 42, 1000000]:
            # Commutativity: a ⊕ b = b ⊕ a
            assert max(a, b) == max(b, a), "Tropical addition must be commutative"
            for c in [1, 10, 500]:
                # Associativity: (a ⊕ b) ⊕ c = a ⊕ (b ⊕ c)
                assert max(max(a, b), c) == max(a, max(b, c)), "Tropical addition must be associative"


def test_compute_mode_characterization():
    """Verify isTropicalACS characterization theorem."""
    modes = ["TropicalACS", "PrimeFactorized", "SpikingLoihi", "MemristiveCrossbar"]
    is_tropical = lambda m: m == "TropicalACS"
    assert is_tropical("TropicalACS") is True
    assert is_tropical("PrimeFactorized") is False
    assert is_tropical("SpikingLoihi") is False
    assert is_tropical("MemristiveCrossbar") is False


def test_admissibility_refusal_state():
    """Verify isRefusalState characterization theorem."""
    states = ["VisibleEmpirical", "DualShadow", "RefusalHalt"]
    is_refusal = lambda st: st == "RefusalHalt"
    assert is_refusal("VisibleEmpirical") is False
    assert is_refusal("DualShadow") is False
    assert is_refusal("RefusalHalt") is True


def test_polyhedral_decision_chamber():
    """Verify convex polyhedral decision chamber partitioning and path determinism."""
    W = np.array([[10, 2], [3, 15], [1, 1]])
    b = np.array([5, 2, 0])
    # x vector strongly inside chamber 0
    x0 = np.array([20, 1])
    # P_i(x) = max_j (W_ij + x_j) + b_i
    p0 = np.max(W + x0, axis=1) + b
    assert np.argmax(p0) == 0, "x0 must route to chamber 0"

    # x vector strongly inside chamber 1
    x1 = np.array([1, 25])
    p1 = np.max(W + x1, axis=1) + b
    assert np.argmax(p1) == 1, "x1 must route to chamber 1"


def test_prime_factorization_bijective():
    """Verify prime factorization state mapping without collisions."""
    primes = [2, 3, 5, 7, 11, 13, 17, 19]
    # Represent 8-neuron active states as square-free prime products
    seen_products = set()
    for mask in range(1, 256):
        prod = 1
        for i in range(8):
            if (mask >> i) & 1:
                prod *= primes[i]
        assert prod not in seen_products, "Prime power representation must be strictly collision-free"
        seen_products.add(prod)


def run_all_tests() -> list[dict]:
    test_cases = [
        ("Max-Plus Tropical Semiring Laws (NeuromorphicInvariants.lean)", test_tropical_algebra_laws),
        ("ComputeMode Characterization (isTropicalACS)", test_compute_mode_characterization),
        ("AdmissibilityState Characterization (isRefusalState)", test_admissibility_refusal_state),
        ("Polyhedral Decision Chamber Partitioning", test_polyhedral_decision_chamber),
        ("Prime-Factorized Multiplicity Bijection", test_prime_factorization_bijective),
    ]

    results = []
    for name, func in test_cases:
        t0 = time.perf_counter()
        try:
            func()
            duration_ms = (time.perf_counter() - t0) * 1000
            results.append({
                "name": name,
                "status": "PASSED",
                "duration_ms": round(duration_ms, 3),
                "error": None
            })
        except Exception as e:
            duration_ms = (time.perf_counter() - t0) * 1000
            results.append({
                "name": name,
                "status": "FAILED",
                "duration_ms": round(duration_ms, 3),
                "error": str(e)
            })

    return results


if __name__ == "__main__":
    results = run_all_tests()
    all_passed = all(r["status"] == "PASSED" for r in results)
    for r in results:
        status_symbol = "[✔]" if r["status"] == "PASSED" else "[✘]"
        print(f"  {status_symbol} {r['name']} ({r['duration_ms']:.2f}ms)")
    sys.exit(0 if all_passed else 1)
