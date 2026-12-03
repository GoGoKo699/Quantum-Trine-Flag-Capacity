"""Enumerate encoded coherent information for the equatorial trine channel.

Each early Kraus map is recorded separately. The processor retains only the
tensor product of the maps' residual spaces. Pauli errors sharing a stabilizer
coset act as one logical error and are merged before calculating the entropy.
"""

from itertools import product
import json
import math

import numpy as np
from scipy.sparse import csr_matrix


LABELS = "XYZ"
OMEGA = np.exp(2j * np.pi / 3)
FLAGS = np.stack([np.ones(3), OMEGA ** np.arange(3)], axis=1) / np.sqrt(2)
BENCHMARK = math.log2(4 / 3) / 2


def encode_pauli(word):
    x = sum(1 << i for i, p in enumerate(word) if p in "XY")
    z = sum(1 << i for i, p in enumerate(word) if p in "ZY")
    return x | (z << len(word))


def syndrome(error, generators, n):
    mask = (1 << n) - 1
    x, z = error & mask, error >> n
    return sum(
        ((x & (g >> n)).bit_count() + (z & (g & mask)).bit_count()) % 2 << i
        for i, g in enumerate(generators)
    )


def entropy_unnormalized(matrices):
    eigenvalues = np.linalg.eigvalsh(matrices)
    positive = eigenvalues[eigenvalues > 1e-14]
    return -np.dot(positive, np.log2(positive))


def product_flags(length):
    result = FLAGS
    for _ in range(length - 1):
        result = np.einsum("ia,jb->ijab", result, FLAGS).reshape(-1, result.shape[1] * 2)
    return result


class StabilizerExperiment:
    def __init__(self, n, stabilizers, group_lengths):
        self.n = n
        self.k = n - len(stabilizers)
        self.group_lengths = group_lengths
        assert sum(group_lengths) == n
        generators = [encode_pauli(g) for g in stabilizers]
        group = [0]
        for g in generators:
            assert syndrome(g, generators, n) == 0
            group += [h ^ g for h in group]
        assert len(set(group)) == len(group)

        error_words = ("".join(label) for label in product(LABELS, repeat=n))
        errors = [encode_pauli(word) for word in error_words]
        cosets = [min(error ^ g for g in group) for error in errors]
        syndromes = [syndrome(error, generators, n) for error in errors]
        self.coset_sum = self.grouping(cosets)
        self.syndrome_sum = self.grouping(syndromes)
        self.group_flags = [product_flags(m) for m in group_lengths]

    @staticmethod
    def grouping(labels):
        unique, mapped = np.unique(labels, return_inverse=True)
        return csr_matrix((np.ones(len(labels)), (mapped, np.arange(len(labels)))),
                          shape=(len(unique), len(labels)))

    def rate(self, instruments):
        assert len(instruments) == len(self.group_lengths)
        transformed = [
            [group_flags @ kraus.T for kraus in instrument]
            for group_flags, instrument in zip(self.group_flags, instruments)
        ]
        entropy_coset = entropy_syndrome = 0.0
        for outcome_states in product(*transformed):
            states = outcome_states[0]
            for next_states in outcome_states[1:]:
                rows, cols = states.shape
                next_rows, next_cols = next_states.shape
                states = np.einsum("ia,jb->ijab", states, next_states).reshape(
                    rows * next_rows, cols * next_cols)
            r, d = states.shape
            raw_errors = np.einsum("ai,aj->aij", states, states.conj()).reshape(r, d * d)
            coset = (self.coset_sum @ raw_errors).reshape(-1, d, d) / 3**self.n
            syn = (self.syndrome_sum @ raw_errors).reshape(-1, d, d) / 3**self.n
            entropy_coset += entropy_unnormalized(coset)
            entropy_syndrome += entropy_unnormalized(syn)
        return (self.k - (entropy_coset - entropy_syndrome)) / self.n


def cat(n):
    return ["I" * i + "ZZ" + "I" * (n - 2 - i) for i in range(n - 1)]


def read_projectively(axis):
    plus = np.array([1, OMEGA**axis]) / np.sqrt(2)
    minus = np.array([1, -OMEGA**axis]) / np.sqrt(2)
    return [plus.conj()[None], minus.conj()[None]]


def read_antitrine():
    return [np.sqrt(2/3) * read_projectively(axis)[1] for axis in range(3)]


def weak_antitrine(strength):
    return [sum(np.sqrt((1 + sign * strength) / 3) * (row.conj().T @ row)
                for sign, row in zip((-1, 1), read_projectively(axis)))
            for axis in range(3)]


def unitary_split(unitary):
    assert np.allclose(unitary @ unitary.conj().T, np.eye(4))
    return [unitary[:2], unitary[2:]]


def paired_instruments():
    basis = np.eye(4)
    bell = np.stack([basis[0] + basis[3], basis[0] - basis[3],
                     basis[1] + basis[2], basis[1] - basis[2]]) / np.sqrt(2)
    return {
        "parity": unitary_split(basis[[0, 3, 1, 2]]),
        "bell_interleaved": unitary_split(bell[[0, 2, 1, 3]]),
        "bell_crossed": unitary_split(bell[[0, 3, 1, 2]]),
    }


def rounded(value):
    return float(np.round(value, 12))


def scan_family(n, stabilizers, seed=730, random_splits=12):
    from scipy.stats import unitary_group

    local = StabilizerExperiment(n, stabilizers, [1] * n)
    paired = StabilizerExperiment(n, stabilizers, [2] * (n // 2))
    rng = np.random.default_rng(seed)
    local_best = (-np.inf, None, None)
    for keep in [tuple(range(n // 2)), tuple(range(0, n, 2))]:
        for elementary in product(range(4), repeat=n // 2):
            slots = [None] * n
            for index in keep:
                slots[index] = [np.eye(2)]
            consumed = iter(elementary)
            for index, instrument in enumerate(slots):
                if instrument is None:
                    setting = next(consumed)
                    slots[index] = read_projectively(setting) if setting < 3 else read_antitrine()
            rate = local.rate(slots)
            if rate > local_best[0]:
                local_best = rate, keep, elementary

    instruments = paired_instruments()
    instruments.update({f"haar_{i}": unitary_split(unitary_group.rvs(4, random_state=rng))
                        for i in range(random_splits)})
    rates = {name: rounded(paired.rate([instrument] * (n // 2)))
             for name, instrument in instruments.items()}
    return {"n": n, "k": local.k, "local_max": rounded(local_best[0]),
            "local_kept_sites": local_best[1], "local_read_settings": local_best[2],
            "paired_rates": rates}


def main():
    from scipy.optimize import brentq
    from scipy.special import xlogy

    def binary_entropy(probability):
        return -(xlogy(probability, probability) + xlogy(1-probability, 1-probability)) / np.log(2)

    weak_strength = brentq(lambda strength: binary_entropy((1 + strength) / 2) - 0.5, 0, 1)
    weak = weak_antitrine(weak_strength)
    cases = {
        "cat_2": (2, cat(2)),
        "cat_4": (4, cat(4)),
        "cat_6": (6, cat(6)),
        "detecting_4": (4, ["XXXX", "ZZZZ"]),
        "perfect_5": (5, ["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"]),
    }
    print(json.dumps({"benchmark": BENCHMARK, "weak_strength": weak_strength}), flush=True)
    for name, (n, stabilizers) in cases.items():
        result = scan_family(n, stabilizers) if n % 2 == 0 else {"n": n, "k": n - len(stabilizers)}
        local = StabilizerExperiment(n, stabilizers, [1] * n)
        if n <= 4:
            result["weak_antitrine_rate"] = rounded(local.rate([weak] * n))
        if n % 2 == 1:
            keep = n // 2
            result["keep_floor_half_rate"] = rounded(local.rate(
                [[np.eye(2)]] * keep + [read_antitrine()] * (n-keep)))
            result["keep_ceil_half_rate"] = rounded(local.rate(
                [[np.eye(2)]] * (keep + 1) + [read_antitrine()] * (n-keep-1)))
            result["mix_at_half_rate"] = rounded((result["keep_floor_half_rate"] +
                                                   result["keep_ceil_half_rate"]) / 2)
        print(json.dumps({"code": name, **result}), flush=True)


if __name__ == "__main__":
    main()
