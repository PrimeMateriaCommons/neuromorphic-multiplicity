//! Neuromorphic Multiplicity Native Substrate (PrismΞX Compiled)
//!
//! Exposes exact Tropical Max-Plus Add-Compare-Select (ACS) primitives,
//! prime-factorized firing states, and Phase Mirror admissibility tripwires.

#[repr(u32)]
#[derive(Debug, Copy, Clone, PartialEq, Eq)]
pub enum ComputeMode {
    TropicalACS = 0,
    PrimeFactorized = 1,
    SpikingLoihi = 2,
    MemristiveCrossbar = 3,
}

#[repr(u32)]
#[derive(Debug, Copy, Clone, PartialEq, Eq)]
pub enum AdmissibilityState {
    VisibleEmpirical = 0,
    DualShadow = 1,
    RefusalHalt = 2,
}

#[repr(C)]
#[derive(Debug, Copy, Clone, PartialEq, Eq)]
pub struct NeuronProfile {
    pub prime_index: u64,
    pub active_firing: bool,
    pub synaptic_energy_picojoules: u64,
    pub spectral_norm_budget: u64,
}

/// Tropical Max-Plus Addition: a ⊕ b = max(a, b)
#[no_mangle]
pub extern "C" fn prismnm_tropical_add(a: u64, b: u64) -> u64 {
    std::cmp::max(a, b)
}

/// Tropical Max-Plus Multiplication: a ⊗ b = a + b
#[no_mangle]
pub extern "C" fn prismnm_tropical_mul(a: u64, b: u64) -> u64 {
    a.saturating_add(b)
}

/// Check if compute mode is single-cycle Tropical ACS (~0.1 pJ)
#[no_mangle]
pub extern "C" fn prismnm_is_tropical_acs(mode: u32) -> bool {
    mode == ComputeMode::TropicalACS as u32
}

/// Evaluate Phase Mirror Dissonance (PMD) tripwire:
/// If proposed spectral radius expansion breaches contractivity bound, halt fail-closed.
#[no_mangle]
pub extern "C" fn prismnm_evaluate_admissibility(current_norm: u64, proposed_norm: u64, budget: u64) -> u32 {
    if proposed_norm > current_norm + budget {
        AdmissibilityState::RefusalHalt as u32
    } else if proposed_norm == current_norm {
        AdmissibilityState::VisibleEmpirical as u32
    } else {
        AdmissibilityState::DualShadow as u32
    }
}

/// Verify prime-encoded neural network firing state
#[no_mangle]
pub extern "C" fn prismnm_verify_prime_state(primes: *const u64, firings: *const bool, len: usize) -> u64 {
    if primes.is_null() || firings.is_null() || len == 0 {
        return 1;
    }

    let primes_slice = unsafe { std::slice::from_raw_parts(primes, len) };
    let firings_slice = unsafe { std::slice::from_raw_parts(firings, len) };

    let mut state: u64 = 1;
    for i in 0..len {
        if firings_slice[i] {
            state = state.saturating_mul(primes_slice[i]);
        }
    }
    state
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_tropical_arithmetic() {
        assert_eq!(prismnm_tropical_add(10, 25), 25);
        assert_eq!(prismnm_tropical_mul(10, 25), 35);
        assert!(prismnm_is_tropical_acs(ComputeMode::TropicalACS as u32));
        assert!(!prismnm_is_tropical_acs(ComputeMode::SpikingLoihi as u32));
    }

    #[test]
    fn test_phase_mirror_admissibility() {
        // Within budget -> Nominal state
        assert_eq!(
            prismnm_evaluate_admissibility(100, 150, 100),
            AdmissibilityState::DualShadow as u32
        );

        // Exceeds budget -> Fail-closed RefusalHalt
        assert_eq!(
            prismnm_evaluate_admissibility(100, 250, 100),
            AdmissibilityState::RefusalHalt as u32
        );
    }

    #[test]
    fn test_prime_state_encoding() {
        let primes = [2, 3, 5, 7];
        let firings = [true, false, true, false]; // 2^1 * 3^0 * 5^1 * 7^0 = 10
        let state = prismnm_verify_prime_state(primes.as_ptr(), firings.as_ptr(), primes.len());
        assert_eq!(state, 10);
    }
}
