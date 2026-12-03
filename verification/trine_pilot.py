"""Two-use trine-flag ZZ coherent information with quantum side information."""
import argparse
import itertools
import json
import numpy as np
from scipy.optimize import minimize, linprog

LN2 = np.log(2.0)
# Basis |+>, |-> aligned with Z's flag.  The alternate two trines are
# related by the flag basis Pauli Z.  Rotated global phases do not matter.
FLAGS = np.asarray([[0.5, -0.5j * np.sqrt(3)], [0.5, 0.5j * np.sqrt(3)], [1, 0]])
ERRORS = list(itertools.product(range(3), repeat=2))
V = np.array([np.kron(FLAGS[a], FLAGS[b]) for a, b in ERRORS])
TS = np.array([np.outer(v, v.conj()) / 9 for v in V])
EVEN = [[(0, 0), (1, 1)], [(0, 1), (1, 0)], [(2, 2)]]
ODD = [[e] for e in [(0, 2), (1, 2), (2, 0), (2, 1)]]
PARTS = np.array([sum(TS[ERRORS.index(e)] for e in part) for part in EVEN + ODD])
TOTALS = np.array([sum(PARTS[:3]), sum(PARTS[3:])])
TERMS = np.concatenate([PARTS, TOTALS])
SIGNS = np.array([1] * len(PARTS) + [-1] * len(TOTALS))
SWAP = np.eye(4)[[0, 2, 1, 3]]
TWIRL = [np.kron(np.diag([1, a]), np.diag([1, b])) @ s
         for a, b in itertools.product([1, -1], repeat=2)
         for s in [np.eye(4), SWAP]]
BELL = np.array([[1, 0, 0, 1], [1, 0, 0, -1], [0, 1, 1, 0], [0, 1, -1, 0]]) / np.sqrt(2)
BENCH = np.log2(4/3) / 2


def entropy(a):
    lam = np.maximum(np.linalg.eigvalsh(a), 0)
    return -np.sum(lam * np.log2(np.maximum(lam, 1e-300)), axis=-1)


def branch(k, arr=TERMS, signs=SIGNS):
    return float(signs @ entropy(k @ arr @ k.conj().T))


def info(operators):
    operators = [np.asarray(k, dtype=complex) for k in operators]
    completeness = sum(k.conj().T @ k for k in operators)
    if not np.allclose(completeness, np.eye(4), atol=2e-9):
        raise ValueError("Incomplete instrument")
    lc = 1 - sum(map(branch, operators))
    raw_terms = np.concatenate([TS, [np.eye(4)/4]])
    raw_signs = np.array([1]*9 + [-1])
    raw = 1 - sum(branch(k, raw_terms, raw_signs) for k in operators)/2
    return {"logical_coherent_information": lc,
            "coherent_information_per_use": lc/2,
            "raw_error_string_hashing_per_use": raw,
            "max_residual_dimension": max(k.shape[0] for k in operators)}


def measurement_keep_one(basis):
    return [np.kron(row.reshape(1, 2), np.eye(2)) for row in basis]


def projector_split(basis, a):
    b = sorted(set(range(4)) - set(a))
    return [basis[list(a)], basis[b]]


def baselines():
    w = np.exp(2j * np.pi / 3)
    original_basis = np.array([[1, 1], [w**2, -w**2]]) / np.sqrt(2)
    prod_original_basis = np.kron(original_basis, original_basis)
    original_bell = BELL @ prod_original_basis
    anti = np.array([[-v[1].conj(), v[0].conj()] for v in FLAGS])
    return {
        "benchmark": BENCH,
        "keep_one_trace_out_other": info(measurement_keep_one(np.eye(2))) | {
            "logical_coherent_information": 1 - branch(np.eye(2), np.array(
                [p.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2) for p in TERMS])),
            "coherent_information_per_use": (1 - branch(np.eye(2), np.array(
                [p.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2) for p in TERMS])))/2,
            "raw_error_string_hashing_per_use": 1 - branch(
                np.eye(2), np.array([p.reshape(2, 2, 2, 2).trace(axis1=0, axis2=2)
                                     for p in [*TS, np.eye(4)/4]]),
                np.array([1]*9 + [-1]))/2,
        },
        "keep_one_measure_other_antitrine": info(measurement_keep_one(np.sqrt(2/3) * anti.conj())),
        "keep_one_measure_other_Z_flag_basis": info(measurement_keep_one(np.eye(2))),
        "keep_one_measure_other_original_computational": info(measurement_keep_one(original_basis)),
        "keep_one_measure_other_XY_helstrom": info(measurement_keep_one(
            np.array([[1, 1j], [1, -1j]]) / np.sqrt(2))),
        "parity_original_computational": info(projector_split(prod_original_basis, [0, 3])),
        "parity_Z_flag_basis": info(projector_split(np.eye(4), [0, 3])),
        "Bell_original_computational": [
            info(projector_split(original_bell, [0, mate])) for mate in range(1, 4)
        ],
        "Bell_Z_flag_basis": [
            info(projector_split(BELL, [0, mate])) for mate in range(1, 4)
        ],
        "full_flags": info([np.eye(4)]),
    }


def seed_records(seeds):
    return [
        {"weight": p, "real": k.real.tolist(), "imag": k.imag.tolist()}
        for p, k in seeds
    ]


def twirled_operators(seeds):
    return [
        np.sqrt(4 * p / len(TWIRL)) * k @ u
        for p, k in seeds for u in TWIRL
    ]


def summarize_seeds(seeds):
    ops = twirled_operators(seeds)
    metrics = info(ops)
    mean_entropy = sum(p * entropy(k @ k.conj().T) for p, k in seeds)
    return metrics | {
        "residual_entropy_per_block": mean_entropy,
        "memory_efficiency_gap_per_use": metrics["coherent_information_per_use"] - BENCH * mean_entropy,
        "seed_effects": seed_records(seeds),
    }


def constructed_rank_two():
    """Simple explicit feasible effect orbit, suggested by the unrestricted search."""
    a, b = 0.25974446, 0.08482074
    c = 1 - 2 * a - b
    p = 1 / (4 * a)
    phase = -1j
    k = np.array([[np.sqrt(a), phase * np.sqrt(b), 0, 0],
                  [0, 0, np.sqrt(c), phase * np.sqrt(a)]])
    odd = np.eye(4)[[1, 2]] / np.sqrt(2)
    return summarize_seeds([(p, k), (1-p, odd)])


def unpack(x):
    half = len(x) // 2
    return x[:half].reshape(-1, 4) + 1j * x[half:].reshape(-1, 4)


def pack(k):
    return np.concatenate([k.real.ravel(), k.imag.ravel()])


def twirl_features(k):
    d = np.sum(np.abs(k)**2, axis=0)
    return d[[0, 3]]


def normalized_cost(x, multipliers, memory_penalty=0.0):
    n = np.linalg.norm(x)
    k = unpack(x/n)
    ka = k @ TERMS
    kt = k.conj().T
    a = ka @ kt
    lam, u = np.linalg.eigh(a)
    r = np.maximum(lam, 0)
    logs = np.log2(np.maximum(lam, 1e-15))
    cost = float(SIGNS @ (-np.sum(r * logs, axis=-1)))
    gradient = 2 * np.sum(
        SIGNS[:, None, None] *
        (((u * (-logs-1/LN2)[:, None, :]) @ u.conj().transpose(0, 2, 1)) @ ka),
        axis=0)
    if memory_penalty:
        mem_lambda, mem_u = np.linalg.eigh(k @ kt)
        mem_logs = np.log2(np.maximum(mem_lambda, 1e-15))
        cost -= memory_penalty * (np.maximum(mem_lambda, 0) @ mem_logs)
        mem_grad = (mem_u * (-mem_logs-1/LN2)) @ mem_u.conj().T @ k
        gradient += 2 * memory_penalty * mem_grad
    cost -= multipliers @ twirl_features(k)
    gradient[:, [0, 3]] -= 2 * multipliers * k[:, [0, 3]]
    gradient = pack(gradient)
    gradient = (gradient - x/n * (x/n @ gradient))/n
    return cost, gradient


def solve_lp(candidates, memory_penalty):
    a = np.array([[1, *twirl_features(k)] for k in candidates]).T
    c = np.array([branch(k) + memory_penalty * entropy(k @ k.conj().T) for k in candidates])
    result = linprog(c, A_eq=a, b_eq=[1, 1/4, 1/4], bounds=(0, None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    return result


def optimize(cycles, starts, seed, dim=2, compress=False):
    rng = np.random.default_rng(seed)
    candidates = [np.pad(row.reshape(1, 4), ((0, dim-1),(0, 0))).astype(complex)
                  for row in np.eye(4)]
    if dim >= 2:
        candidates += [np.pad(k/np.linalg.norm(k), ((0, dim-2),(0,0))) for k in
                       measurement_keep_one(np.eye(2)) + projector_split(BELL, [0, 2])]
    if dim >= 4:
        candidates += [np.eye(4) / 2]
    if compress:
        anti = np.array([[-v[1].conj(), v[0].conj()] for v in FLAGS])
        candidates += [np.pad(np.kron(a, b).conj().reshape(1, 4), ((0, dim-1), (0, 0)))
                       for a, b in itertools.product(anti, repeat=2)]
    memory_penalty = BENCH / 2 if compress else 0.0
    for step in range(cycles):
        result = solve_lp(candidates, memory_penalty)
        dual = result.eqlin.marginals
        order = np.argsort(result.x)[-3:]
        guesses = [pack(candidates[idx]) for idx in order]
        guesses += [rng.normal(size=8 * dim) for _ in range(starts)]
        lowest = np.inf
        for x in guesses:
            opt = minimize(normalized_cost, x, args=(dual[1:], memory_penalty), jac=True, method="BFGS",
                           options={"gtol": 3e-10, "maxiter": 1000})
            lowest = min(lowest, opt.fun)
            if opt.fun < dual[0] - 5e-10:
                candidates.append(unpack(opt.x / np.linalg.norm(opt.x)))
        value = (1 - 4 * result.fun)/2
        print(f"Cycle {step}: {value:.12f} per use; sampled dual gap "
              f"{max(0., dual[0]-lowest):.9g}; {len(candidates)} candidate effects", flush=True)
        if dual[0] - lowest < 5e-10:
            break
    result = solve_lp(candidates, memory_penalty)
    seeds = [(p, k) for p, k in zip(result.x, candidates) if p > 1e-12]
    return summarize_seeds(seeds) | {
        "cycles": step + 1,
        "starts_per_cycle": starts,
        "random_seed": seed,
        "scope": "numerical column generation; no global dual certificate",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cycles", default=12, type=int)
    parser.add_argument("--starts", default=35, type=int)
    parser.add_argument("--seed", default=502, type=int)
    parser.add_argument("--output")
    parser.add_argument("--dim", type=int, choices=[2, 3, 4], default=2)
    parser.add_argument("--compress", action="store_true")
    args = parser.parse_args()
    data = baselines()
    data["constructed_rank_two"] = constructed_rank_two()
    if args.cycles:
        field = "compression_search" if args.compress else "rank_two_joint_search"
        data[field] = optimize(args.cycles, args.starts, args.seed, args.dim, args.compress)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
            handle.write("\n")
    else:
        print(json.dumps(data, indent=2))
