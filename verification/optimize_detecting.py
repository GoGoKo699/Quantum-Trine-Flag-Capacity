"""Search pair preprocessing for the [[4,2,2]] code with 2 kept flag qubits."""

from argparse import ArgumentParser
import json

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.stats import unitary_group

from trine_stabilizer import StabilizerExperiment, read_antitrine, rounded, unitary_split


X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULIS = [np.eye(2), X, Y, Z]
GENERATORS = np.stack([np.kron(p, q) for p in PAULIS for q in PAULIS][1:])


def matrix_unitary(parameters):
    return expm(1j * np.einsum("a,aij->ij", parameters, GENERATORS))


def antitrine_split(unitary):
    return [np.kron(row, np.eye(2)) @ unitary for row in read_antitrine()]


def main():
    parser = ArgumentParser()
    parser.add_argument("--random-starts", type=int, default=12)
    parser.add_argument("--output", default="detecting_optimization.npz")
    args = parser.parse_args()
    rng = np.random.default_rng(9822)
    trial = StabilizerExperiment(4, ["XXXX", "ZZZZ"], [2, 2])
    best = {"rate": -np.inf}
    for make_instrument in (antitrine_split, unitary_split):
        initial_unitaries = [np.eye(4)] + [unitary_group.rvs(4, random_state=rng)
                                         for _ in range(args.random_starts)]
        for i, base in enumerate(initial_unitaries):
            def shared_objective(parameters):
                instrument = make_instrument(matrix_unitary(parameters) @ base)
                return -trial.rate([instrument, instrument])

            opts = {"maxiter": 200, "ftol": 1e-11, "gtol": 1e-6}
            shared = minimize(shared_objective, np.zeros(15), method="L-BFGS-B", options=opts)
            representative = matrix_unitary(shared.x) @ base

            def independent_objective(parameters):
                first = make_instrument(matrix_unitary(parameters[:15]) @ representative)
                second = make_instrument(matrix_unitary(parameters[15:]) @ representative)
                return -trial.rate([first, second])

            for independent_seed in (np.zeros(30), rng.normal(0, 0.15, 30)):
                independent = minimize(independent_objective, independent_seed,
                                       method="L-BFGS-B", options=opts)
                if -independent.fun > best["rate"]:
                    best = {"family": make_instrument.__name__, "rate": rounded(-independent.fun),
                            "shared_rate": rounded(-shared.fun), "start": i}
                    first = matrix_unitary(independent.x[:15]) @ representative
                    second = matrix_unitary(independent.x[15:]) @ representative
                    np.savez(args.output, first=first, second=second,
                             instrument_family=best["family"], rate=-independent.fun)
            print(json.dumps({"family": make_instrument.__name__, "start": i,
                              "shared_rate": rounded(-shared.fun), "best": best}), flush=True)


if __name__ == "__main__":
    main()
