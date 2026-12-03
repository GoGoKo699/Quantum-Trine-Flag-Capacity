from itertools import product

import sympy as sp


OMEGA = (-1 + sp.I * sp.sqrt(3)) / 2
FLAG_CYCLE = sp.diag(OMEGA, sp.conjugate(OMEGA))
PAULIS = (
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -sp.I], [sp.I, 0]]),
    sp.diag(1, -1),
)


def simplify_complex(expression):
    return sp.simplify(sp.expand_complex(expression))


def check_fourier_matching():
    alpha, beta, a, b, c_real, c_imag = sp.symbols(
        "alpha beta a b c_real c_imag", real=True
    )
    flag = sp.Matrix([alpha, beta])
    matrix = sp.Matrix([
        [a, c_real + sp.I * c_imag],
        [c_real - sp.I * c_imag, b],
    ])
    flags = [FLAG_CYCLE**i * flag for i in range(3)]
    for r in range(3):
        block = OMEGA**(-r) * matrix * FLAG_CYCLE.inv()
        contraction = sum(
            sign * (ket.H * block * ket)[0]
            for sign, ket in zip((-1, -1, 1), flags)
        )
        expected = OMEGA**(-r) * (
            -alpha**2 * sp.conjugate(OMEGA) * a
            - beta**2 * OMEGA * b
            + 4 * alpha * beta * c_real
        )
        assert simplify_complex(contraction - expected) == 0

    u, v, s = sp.symbols("u v s", real=True)
    weights_a = sp.symbols("a0:3", real=True)
    weights_b = sp.symbols("b0:3", real=True)
    correlations = sp.symbols("c0:3", real=True)
    left = sum(
        OMEGA**(-r) * (
            -u * sp.conjugate(OMEGA) * weights_a[r]
            - v * OMEGA * weights_b[r]
            + 4 * s * correlations[r]
        )
        for r in range(3)
    )
    matching_residual = simplify_complex(sp.re(left - 3 * (u * OMEGA + v / OMEGA)))
    expected_residual = (
        2 - sp.Rational(3, 2) * (u * weights_a[2] + v * weights_b[1])
        - 2 * s * (correlations[1] + correlations[2] - 2 * correlations[0])
    )
    normalized = {
        v: 1 - u,
        weights_a[2]: 1 - weights_a[0] - weights_a[1],
        weights_b[2]: 1 - weights_b[0] - weights_b[1],
    }
    assert sp.expand((matching_residual - expected_residual).subs(normalized)) == 0


def check_boundary_certificate():
    u, s = sp.symbols("u s", real=True)
    v = 1 - u
    three_halves = sp.Rational(3, 2)
    upper_bound = sp.diag(three_halves * u + s, s)
    matrices = (
        sp.Matrix([[0, -2 * s], [-2 * s, 0]]),
        sp.Matrix([[0, s], [s, three_halves * v]]),
        sp.Matrix([[three_halves * u, s], [s, 0]]),
    )
    expected_determinants = (
        3 * s * (u / 2 - s),
        three_halves * s * (u - v - three_halves * s),
        0,
    )
    for matrix, expected in zip(matrices, expected_determinants):
        residual = sp.expand((upper_bound - matrix).det() - expected)
        assert sp.factor(residual.subs(s**2, u * v)) == 0

    assert sp.expand(u**2 - 4 * u * v - u * (5 * u - 4)) == 0
    assert sp.expand(u * v - 4 * v**2 - v * (5 * u - 4)) == 0
    assert sp.expand(
        (u - v)**2 - three_halves**2 * u * v - (5 * u - 4) * (5 * u - 1) / 4
    ) == 0
    assert sp.expand((2 - three_halves * u)**2 - 4 * u * v - (5 * u / 2 - 2)**2) == 0


def check_endpoint_degrader():
    flag = sp.Matrix([2, 1]) / sp.sqrt(5)
    flags = [FLAG_CYCLE**i * flag for i in range(3)]
    fourier_block = sp.ones(2)
    assert fourier_block == sp.ones(2, 1) * sp.ones(1, 2)
    blocks = [
        [
            FLAG_CYCLE**i * (OMEGA**(2 * (i - j)) * fourier_block / 3) * FLAG_CYCLE**(-j)
            for j in range(3)
        ]
        for i in range(3)
    ]
    identity = sum((blocks[i][i] for i in range(3)), sp.zeros(2))
    assert (identity - sp.eye(2)).applyfunc(simplify_complex) == sp.zeros(2)

    for i, j in product(range(3), repeat=2):
        candidate = sp.zeros(2)
        for k, pauli in enumerate(PAULIS):
            amplitude = (flags[k].H * blocks[i][j] * flags[k])[0]
            candidate += amplitude * pauli * PAULIS[i] * PAULIS[j] * pauli
        expected = (flags[i].H * flags[j])[0] * PAULIS[i] * PAULIS[j]
        assert (candidate - expected).applyfunc(simplify_complex) == sp.zeros(2)


if __name__ == "__main__":
    check_fourier_matching()
    check_boundary_certificate()
    check_endpoint_degrader()
    print("Fourier matching, the dual certificate, and all nine endpoint equations verified exactly.")
