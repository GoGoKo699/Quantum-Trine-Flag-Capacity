"""Search all logical Bloch directions for the supplied two-use ZZ instrument."""
import argparse
import json
import numpy as np
from scipy.optimize import minimize
from trine_pilot import ERRORS, EVEN, ODD, LN2, TWIRL, V

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
BASIS = np.array([I, X, Y, Z]) / 2
SYNDROME_PAULIS = [[X, X @ Z, I], [Z, I, X @ Z, X]]


def reconstruct(seed_effects):
    for record in seed_effects:
        k = np.array(record["real"]) + 1j * np.array(record["imag"])
        for u in TWIRL:
            yield np.sqrt(4 * float(record["weight"]) / len(TWIRL)) * k @ u


def blocks(operators):
    for k in operators:
        proj = k @ V.T / 3
        for groups, paulis in zip([EVEN, ODD], SYNDROME_PAULIS):
            labels = [ERRORS.index(error) for group in groups for error in group]
            ps = np.array([p for group, p in zip(groups, paulis) for _ in group])
            z = proj[:, labels]
            j = np.einsum("aj,bj->jab", z, z.conj())
            ab = np.einsum("eij,rjk,emk->erim", ps, BASIS, ps.conj())
            out = np.einsum("erim,eab->riamb", ab, j).reshape(4, 2*k.shape[0], 2*k.shape[0])
            inner = np.einsum("eij,rjk,fik->ref", ps, BASIS, ps.conj())
            env = inner * (z.T @ z.conj())
            yield 1, out
            yield -1, env


def pad_terms(terms):
    max_size = max(a.shape[-1] for _, a in terms)
    signs = np.array([s for s, _ in terms])
    mats = np.array([
        np.pad(a, ((0, 0), (0, max_size-a.shape[1]), (0, max_size-a.shape[2])))
        for _, a in terms
    ])
    return signs, mats


def objective(b, terms, gradient=False):
    n = np.append(1, b)
    sign, mats = terms
    rho = np.einsum("trjk,r->tjk", mats, n)
    if gradient:
        es, vecs = np.linalg.eigh(rho)
    else:
        es = np.linalg.eigvalsh(rho)
    nonnegative = np.maximum(es, 0.)
    logs = np.log2(np.maximum(nonnegative, 1e-14))
    total = sign @ (-np.sum(nonnegative * logs, axis=-1))
    if gradient:
        sgrad = (vecs * (-logs - 1/LN2)[:,None,:]) @ vecs.conj().transpose(0,2,1)
        grad = np.einsum("t,tij,trji->r", sign, sgrad, mats[:,1:]).real
    return (total, grad) if gradient else total


def run(instrument, num_starts, seed):
    ops = tuple(reconstruct(instrument))
    terms = pad_terms(list(blocks(ops)))
    rng = np.random.default_rng(seed)
    directions = np.vstack([np.eye(3), -np.eye(3), rng.normal(size=(num_starts, 3))])
    directions /= np.linalg.norm(directions, axis=1)[:,None]
    grids = {r: max(objective(r * d, terms) for d in directions) for r in np.linspace(0,1,11)}
    starts = [np.zeros(3)] + list(directions * rng.uniform(0, 0.995, size=(len(directions),1)))

    def minimize_objective(b):
        value, grad = objective(b, terms, True)
        return -value, -grad

    best = (objective(np.zeros(3), terms), np.zeros(3))
    norm = {"type":"ineq", "fun":lambda b: 1 - b@b, "jac":lambda b: -2*b}
    for b0 in starts:
        result = minimize(minimize_objective, b0, jac=True, method="SLSQP", constraints=[norm],
                          options={"ftol": 1e-12, "maxiter": 120})
        if np.linalg.norm(result.x) <= 1 + 1e-9 and -result.fun > best[0]:
            best = (-result.fun, result.x)
    return {"per_physical_use": float(best[0]/2), "logical_bloch": best[1].tolist(),
            "grid_best_per_use": {r: float(v/2) for r,v in grids.items()},
            "seed": seed, "random_directions": num_starts, "optimizer_starts": len(starts),
            "scope":"numerical optimization of logical input for fixed rank-two instrument"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instrument")
    parser.add_argument("--starts", type=int, default=64)
    parser.add_argument("--seed", type=int, default=711)
    args = parser.parse_args()
    with open(args.instrument, encoding="utf-8") as handle:
        record = json.load(handle)["constructed_rank_two"]
    print(json.dumps(run(record["seed_effects"], args.starts, args.seed), indent=2))
