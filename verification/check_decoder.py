"""Check syndrome-first decoding on small equatorial trine examples."""

from collections import defaultdict
from itertools import product
from math import comb, log2, sqrt

import numpy as np


def trine_flags():
    """Return the three normalized flag column vectors as rows."""
    angles = 2 * np.pi * np.arange(3) / 3
    return np.column_stack((np.ones(3), np.exp(1j * angles))) / sqrt(2)


def positive_root(matrix):
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    assert np.min(eigenvalues) >= -1e-12
    eigenvalues[np.abs(eigenvalues) < 1e-12] = 0
    return (eigenvectors * np.sqrt(eigenvalues)) @ eigenvectors.conj().T


def check_two_use_pgm(flags):
    """Compute the exact-label and logical successes of the ZZ-check PGM."""
    labels_by_syndrome = defaultdict(list)
    for label in product(range(3), repeat=2):
        a, b = label
        syndrome = int((a < 2) != (b < 2))
        labels_by_syndrome[syndrome].append(label)

    guess_success = 0.0
    logical_success = 0.0
    for labels in labels_by_syndrome.values():
        states = np.array([np.kron(flags[a], flags[b]) for a, b in labels]).T
        gram = states.conj().T @ states
        # For equal priors the conditional outcome probabilities are
        # entrywise squared magnitudes of the Gram matrix square root.
        probabilities = np.abs(positive_root(gram)) ** 2
        assert np.allclose(probabilities.sum(axis=0), 1.0, atol=1e-12)
        guess_success += np.trace(probabilities) / 9
        for i, true_label in enumerate(labels):
            for j, guess in enumerate(labels):
                same_logical = true_label == guess or all(
                    {a, b} == {0, 1} for a, b in zip(true_label, guess)
                )
                # A guess that differs by ZZ also corrects both codewords.
                if same_logical:
                    logical_success += probabilities[j, i] / 9

    assert abs(guess_success - 0.7511263602990108) < 1e-12
    assert abs(logical_success - (26 / 45 + sqrt(5) / 60 + sqrt(6) / 18)) < 1e-12
    assert logical_success > 0.75
    print(f"Two-use ZZ check: label success {guess_success:.12f}, "
          f"entanglement fidelity {logical_success:.12f}.")


def binary_entropy(p):
    return -sum(q * log2(q) for q in (p, 1 - p) if q > 0)


def repetition_formula(n):
    likelihoods = [
        (w, comb(n, w) * (2 / 3)**w * (1 / 3)**(n - w))
        for w in range(n // 2 + 1, n + 1)
    ]
    majority_mass = sum(weight for _, weight in likelihoods)
    phase_gain = sum(
        weight * (1 - binary_entropy((1 + (sqrt(3) / 2)**w) / 2))
        for w, weight in likelihoods
    )
    residual_bit_entropy = (
        (1 + 2.0**(-n)) * majority_mass * binary_entropy(1 / (2**n + 1))
    )
    return phase_gain + 3.0**(-n) - residual_bit_entropy


def flag_measurement_probabilities(flags):
    """Index by expected bit, actual Pauli label, detector outcome."""
    fx, fy, fz = flags
    _, helstrom = np.linalg.eigh(np.outer(fx, fx.conj()) - np.outer(fy, fy.conj()))
    zeros = np.column_stack((fz, (-fz[1].conj(), fz[0].conj())))
    probabilities = np.abs(np.stack([
        flags @ zeros.conj(),
        flags @ helstrom.conj(),
    ])) ** 2
    assert np.allclose(probabilities.sum(axis=2), 1.0, atol=1e-12)
    return probabilities


def check_local_repetition(n, probabilities):
    """Enumerate the joint law of record and residual logical Pauli."""
    assert n % 2 == 1
    masses = defaultdict(lambda: np.zeros((4, 2**n)))
    for errors in product(range(3), repeat=n):
        x = tuple(int(error < 2) for error in errors)
        syndrome = tuple(a ^ b for a, b in zip(x, x[1:]))
        logical_x = int(sum(x) < n / 2)
        expected_x = tuple(bit ^ logical_x for bit in x)
        logical_z = sum(error != 0 for error in errors) % 2
        logical = 2 * logical_x + logical_z

        outcomes = np.ones(1)
        for expected, error in zip(expected_x, errors):
            outcomes = np.multiply.outer(outcomes, probabilities[expected, error])
        masses[syndrome][logical] += outcomes.ravel() / 3**n

    entropy = 0.0
    total_mass = 0.0
    for by_syndrome in masses.values():
        marginal = np.broadcast_to(by_syndrome.sum(axis=0), by_syndrome.shape)
        total_mass += marginal[0].sum()
        positive = by_syndrome > 0
        p = by_syndrome[positive]
        entropy -= np.sum(p * np.log2(p / marginal[positive]))
    coherent_info = 1 - entropy

    assert abs(total_mass - 1) < 1e-12
    assert abs(coherent_info - repetition_formula(n)) < 1e-12
    if n == 5:
        assert abs(coherent_info - 0.056516171782493) < 1e-12

    print(f"Local {n}-use repetition: coherent information "
          f"{coherent_info:.12f} per block.")


if __name__ == "__main__":
    trines = trine_flags()
    check_two_use_pgm(trines)
    probability_table = flag_measurement_probabilities(trines)
    for uses in (1, 3, 5, 7):
        check_local_repetition(uses, probability_table)
