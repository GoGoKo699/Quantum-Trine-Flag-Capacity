"""Verify the matched-memory results with two independent syndrome enumerations."""

import numpy as np

from trine_pilot import baselines, constructed_rank_two, twirled_operators
from trine_stabilizer import OMEGA, StabilizerExperiment, cat, paired_instruments, read_antitrine, read_projectively


def verify(label, actual, expected):
    if not np.isclose(actual, expected, atol=2e-10, rtol=0):
        raise AssertionError(f"{label}: expected {expected:.12f}, got {actual:.12f}")
    print(f"{label}: {actual:.12f} qubits/use")


def main():
    keep = [np.eye(2)]
    anti = read_antitrine()
    half = np.log2(4/3) / 2
    records = baselines()
    two_local = StabilizerExperiment(2, ["ZZ"], [1, 1])
    two_joint = StabilizerExperiment(2, ["ZZ"], [2])
    pairs = paired_instruments()
    expected = {
        "keep_one_measure_other_antitrine": (two_local.rate([keep, anti]), 0.1383458330929478),
        "parity_original_computational": (two_joint.rate([pairs["parity"]]), -0.03225720718694891),
        "bell_interleaved": (two_joint.rate([pairs["bell_interleaved"]]), -0.004177973610196228),
        "bell_crossed": (two_joint.rate([pairs["bell_crossed"]]), 0.053897196187993046),
    }
    records["bell_interleaved"] = records["Bell_original_computational"][1]
    records["bell_crossed"] = records["Bell_original_computational"][2]
    for label, (independent, target) in expected.items():
        verify(label, records[label]["coherent_information_per_use"], target)
        verify(f"{label} (independent)", independent, target)
    verify("raw hashing, keep one and read anti-trine",
           records["keep_one_measure_other_antitrine"]["raw_error_string_hashing_per_use"], half)

    explicit = constructed_rank_two()
    seeds = [(r["weight"], np.array(r["real"]) + 1j * np.array(r["imag"]))
             for r in explicit["seed_effects"]]
    physical_to_aligned = np.array([[1, OMEGA], [1, -OMEGA]]) / np.sqrt(2)
    conversion = np.kron(physical_to_aligned, physical_to_aligned)
    instrument = [k @ conversion for k in twirled_operators(seeds)]
    assert all(k.shape == (2, 4) for k in instrument)
    assert np.allclose(sum(k.conj().T @ k for k in instrument), np.eye(4), atol=2e-10)
    verify("joint rank two", explicit["coherent_information_per_use"], 0.18223582387928217)
    verify("joint rank two (independent)", two_joint.rate([instrument]), 0.18223582387928217)
    verify("raw hashing, joint rank two", explicit["raw_error_string_hashing_per_use"], 0.157181754771)

    detection = StabilizerExperiment(4, ["XXXX", "ZZZZ"], [1] * 4)
    verify("[[4,2,2]], keep two and read anti-trine",
           detection.rate([keep, keep, anti, anti]), 0.1847827901596)
    pairwise_detection = StabilizerExperiment(4, ["XXXX", "ZZZZ"], [2, 2])
    verify("[[4,2,2]], joint rank two on both pairs",
           pairwise_detection.rate([instrument, instrument]), 0.136994483432)
    verify("[[4,1]], keep two and read anti-trine",
           StabilizerExperiment(4, cat(4), [1]*4).rate([keep, keep, anti, anti]), 0.061915942756)
    verify("[[6,1]], keep three and read projectively",
           StabilizerExperiment(6, cat(6), [1]*6).rate(
               [keep, read_projectively(0), keep, read_projectively(1), keep, read_projectively(0)]),
           0.030104526088)

    perfect = StabilizerExperiment(5, ["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"], [1]*5)
    half_memory = (perfect.rate([keep]*2 + [anti]*3) + perfect.rate([keep]*3 + [anti]*2)) / 2
    verify("[[5,1,3]], mix keeping two and three flags", half_memory, 0.112002862318)


if __name__ == "__main__":
    main()
