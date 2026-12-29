"""Expand the two determinant identities directly from channel matrix units."""
import sympy as sp

z, v, x, y, s = sp.symbols("z v x y s", real=True)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.diag(1, -1)
I = sp.eye(2)
paulis = [X, Y, Z]
flags = [I + v*(a*X + b*Z) for a, b in [
    (-sp.sqrt(3)/2, -sp.S.Half), (sp.sqrt(3)/2, -sp.S.Half), (0, 1)]]
rho = (I + x*X + y*Y + s*Z)/2
direct = sum((sp.kronecker_product(p*rho*p, f) for p, f in zip(paulis, flags)), sp.zeros(4))
gram = sp.Matrix(3, 3, lambda i, j: sp.trace(paulis[i]*rho*paulis[j]))
# Move one square root around the determinant, avoiding symbolic square roots.
env = sp.kronecker_product(gram, I)*sp.diag(*flags)

t = x*x + y*y + s*s
ut2 = x*x*y*y + x*x*s*s + y*y*s*s
w = v*v
D = 1-w
c = z + sp.Rational(3, 2)
h = z*z + 2*z + D
expected_b = c**4 - (1+4*w)*c*c*t/2 + (1-4*w)**2*t*t/16 + 3*w*D*ut2
linear = (2-w)*z**4 + (8-6*w)*z**3 + D*(12-3*w)*z*z + 8*D**2*z + 2*D**3
expected_e = h**3 - linear*t + D**2*h*t*t + 3*w*D*z*z*ut2

for matrix, expected in [(direct, expected_b), (env, expected_e)]:
    # Both dimensions are even, so det(-zI - A) = det(zI + A).
    actual = matrix.charpoly().as_expr().subs(sp.Symbol("lambda"), -z)
    assert sp.expand(actual - expected) == 0
print("Receiver and environment identities verified for symbolic v and Bloch components.")
