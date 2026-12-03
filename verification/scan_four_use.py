"""Exhaust all four-use stabilizer codes for bare keep-two / anti-trine readout."""

from itertools import combinations_with_replacement, product
import json

import numpy as np

from trine_stabilizer import StabilizerExperiment, encode_pauli, read_antitrine, rounded, syndrome


def local_types(check_count):
    """Local check columns modulo the six permutations of nonidentity Paulis."""
    columns = []
    for paulis in product("IXYZ", repeat=check_count):
        used = list(dict.fromkeys(p for p in paulis if p != "I"))
        canonical = dict(zip(used, "XYZ"))
        canonical["I"] = "I"
        if all(p == canonical[p] for p in paulis):
            columns.append(paulis)
    return columns


def valid_generators(checks):
    encoded = [encode_pauli(check) for check in checks]
    if any(syndrome(error, encoded, 4) != 0 for error in encoded):
        return False
    group = [0]
    for check in encoded:
        group += [present ^ check for present in group]
    return len(group) == len(set(group))


def main():
    instrument = [[np.eye(2)]] * 2 + [read_antitrine()] * 2
    best = (-np.inf, None)
    for check_count in range(4):
        pairs = list(combinations_with_replacement(local_types(check_count), 2))
        valid_count = 0
        best = (-np.inf, None)
        for keep, read in product(pairs, repeat=2):
            checks = ["".join(row) for row in zip(*keep, *read)]
            if not valid_generators(checks):
                continue
            valid_count += 1
            code = StabilizerExperiment(4, checks, [1] * 4)
            rate = code.rate(instrument)
            if rate > best[0] + 1e-11:
                best = (rate, checks)
        print(json.dumps({"n": 4, "k": 4 - check_count, "trials": valid_count,
                          "best_rate": rounded(best[0]), "checks": best[1]}), flush=True)


if __name__ == "__main__":
    main()
