from itertools import product

import numpy as np
import sympy as sp


def swap_operators():
    zero = sp.Integer(0)
    one = sp.Integer(1)
    paulis = (
        sp.eye(2),
        sp.Matrix([[zero, one], [one, zero]]),
        sp.Matrix([[zero, -sp.I], [sp.I, zero]]),
        sp.diag(one, -one),
    )
    bell = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
    bells = [sp.kronecker_product(sp.eye(2), p) * bell for p in paulis]
    isometry = sp.Matrix.hstack(
        *(sp.kronecker_product(b, p) for b, p in zip(bells, paulis))
    )
    swap = sp.zeros(8)
    for a, b, c in product(range(2), repeat=3):
        swap[4 * a + 2 * b + c, 4 * a + 2 * c + b] = 1
    h = sp.ones(4) / 2
    for i in range(1, 4):
        for j in range(1, 4):
            if i != j:
                h[i, j] = -sp.Rational(1, 2)
    assert isometry.H * isometry == sp.eye(8)
    assert isometry.H * swap * isometry == sp.kronecker_product(h, sp.eye(2))
    omega = (-1 + sp.I * sp.sqrt(3)) / 2
    flags = [sp.Matrix([1, omega**i]) / sp.sqrt(2) for i in range(3)]
    assert (flags[0] + omega * flags[1] + omega**2 * flags[2]).applyfunc(
        sp.simplify
    ) == sp.zeros(2, 1)
    return tuple(np.asarray(x, dtype=complex) for x in (
        isometry, h, swap, sp.Matrix.hstack(*bells)
    )), np.array([np.asarray(x, dtype=complex) for x in paulis])


def kron_all(matrices):
    result = np.array([[1]])
    for matrix in matrices:
        result = np.kron(result, matrix)
    return result


def check_complement(paulis):
    omega = np.exp(2j * np.pi / 3)
    block_unitary = np.zeros((6, 6), dtype=complex)
    for j in range(3):
        block_unitary[2 * j:2 * j + 2, 2 * j:2 * j + 2] = paulis[j + 1]
    for t in [0.1, 1 / 3, 0.4, 0.5, 2 / 3, 0.9]:
        flags = np.array([[np.sqrt(1 - t), np.sqrt(t) * omega**j] for j in range(3)])
        gram = flags @ flags.conj().T / 3
        choi_pt = np.block([
            [gram[i, j] * paulis[j + 1] @ paulis[i + 1] / 2 for j in range(3)]
            for i in range(3)
        ])
        expected = np.kron(2 * np.eye(3) / 3 - gram, np.eye(2)) / 2
        assert np.allclose(block_unitary @ choi_pt @ block_unitary, expected)
        assert np.allclose(
            np.linalg.eigvalsh(choi_pt),
            np.repeat(np.sort(np.array([2 / 3, t - 1 / 3, 2 / 3 - t])) / 2, 2),
        )
    print("Complement partial transpose checked at six latitudes, including both endpoints.")


def check_joint_measurements(isometry, swap, bells):
    random = np.random.default_rng(389)
    omega = np.exp(2j * np.pi / 3)
    flags = np.array([[1, omega**j] for j in range(3)]) / np.sqrt(2)
    for n in [1, 2, 3]:
        u = kron_all([isometry] * n)
        s = kron_all([swap] * n)
        for _ in range(3):
            m = random.normal(size=2**n) + 1j * random.normal(size=2**n)
            m /= np.linalg.norm(m)
            if n > 1:
                assert np.linalg.matrix_rank(m.reshape(2, -1)) > 1
            v = np.zeros([4] * n, dtype=complex)
            marginal = np.zeros((4**n, 4**n), dtype=complex)
            for indices in product(range(3), repeat=n):
                flag = kron_all([flags[j] for j in indices]).ravel()
                amplitude = np.vdot(m, flag) / np.sqrt(3**n)
                v[tuple(j + 1 for j in indices)] = amplitude * omega**sum(indices)
                b = kron_all([bells[:, j + 1] for j in indices]).ravel()
                marginal += abs(amplitude)**2 * np.outer(b, b.conj())

            columns = np.zeros((8**n, 2**n), dtype=complex)
            ordered = tuple(axis for j in range(n) for axis in (j, n + j))
            for q in range(2**n):
                basis_column = np.eye(2**n)[:, q].reshape([2] * n)
                coordinates = np.tensordot(v, basis_column, axes=0)
                coordinates = coordinates.transpose(ordered).ravel()
                columns[:, q] = u @ coordinates
            assert np.allclose(s @ columns, columns)
            ordered = (tuple(i for i in range(3 * n) if i % 3 != 2)
                       + tuple(range(2, 3 * n, 3)) + (3 * n,))
            purification = columns.reshape([2] * (3 * n) + [2**n])
            purification = purification.transpose(ordered).reshape(4**n, 4**n)
            actual = purification @ purification.conj().T / 2**n
            assert np.allclose(actual, marginal)
        print(f"Swap invariance and exact conditioned marginal checked for 3 POVM effects at n={n}.")


if __name__ == "__main__":
    (isometry, h, swap, bells), paulis = swap_operators()
    assert np.allclose(h @ np.array([0, 1, -1, 0]), [0, 1, -1, 0])
    print("Pauli swap matrix and trine vector dependence verified symbolically.")
    check_complement(paulis)
    check_joint_measurements(isometry, swap, bells)
