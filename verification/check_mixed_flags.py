"""Certify mixed-trine superadditivity with rational comparisons (nats internally)."""
from fractions import Fraction as F
from math import isqrt, comb

V = F(83, 100)
W = V*V
D = 1-W


def log_bounds(x, terms=19):
    """Bound ln(x) using powers of two and a positive atanh series."""
    assert isinstance(x, F) and x > 0
    if x < 1:
        a, b = log_bounds(1/x, terms)
        return -b, -a
    k = 0
    while x > 2:
        x /= 2
        k += 1
    s = (x-1)/(x+1)
    total = 2*sum(s**(2*j+1)/(2*j+1) for j in range(terms))
    tail = 2*s**(2*terms+1)/((2*terms+1)*(1-s*s))
    p, q = log_bounds(F(2), terms) if k else (0, 0)
    return total+k*p, total+tail+k*q


def receiver(k, u):
    """Exact receiver coefficient, using only u=0 and u=1/3."""
    nums = ((1+2*V)**2, (1-2*V)**2) if u == 0 else (1, 1+8*W)
    return sum((F(x)/9)**k for x in nums)/(4*k*(2*k-1))


def environment(k, z, u):
    h = z*z + 2*z + D
    a = ((2-W)*z**4 + (8-6*W)*z**3 + D*(12-3*W)*z*z
         + 8*D**2*z + 2*D**3)/h**3
    b = (D**2*h + 3*u*W*D*z*z)/h**3
    p, q = 2, a
    for _ in range(k-1):
        p, q = q, a*q - b*p
    return q/(6*k)


def single_use():
    upper = log_bounds(F(4, 3))[1]
    upper += sum(p*log_bounds(p)[1] for p in [(1+V)/2, (1-V)/2])
    assert upper < -F(31, 10000)
    print("Center upper bound (nats)", float(upper))
    scale = 10**12
    bounds = iter([39, 131, 43, 86, 87, 79])  # units of 1e-5 nats
    for k in range(2, 7):
        # k=2 is affine in u. For k>=3 compare min(environment) to max(receiver).
        for u in ([0, F(1, 3)] if k == 2 else [F(1, 3)]):
            total = sum((environment(k, F(j, 512), u)*scale)//1 for j in range(1, 1025))
            lower = F(total, 512*scale) - receiver(k, u if k == 2 else 0)
            print("k =", k, "environment u =", u, "coefficient lower bound", float(lower))
            assert lower > F(next(bounds), 100000)
    assert receiver(7, 0)*6*7*13 < 2*(1-V)


def sqrt_bounds(x):
    scale = 10**20
    p = isqrt(x.numerator*scale*scale//x.denominator)
    return F(p, scale), F(p+1, scale)


def entropy_bounds(lo, hi):
    """Enclose -x ln x, including intervals across the stationary point."""
    assert 0 <= lo <= hi <= 1
    if hi == 0:
        return 0, 0
    assert lo > 0
    return -lo*log_bounds(hi)[1], -hi*log_bounds(lo)[0]


def repetition(n, v):
    """A, B are diagonal. The off-diagonal block flips the m selected flags."""
    A = [(2-v)/6, (2+v)/6]
    B = [(1+v)/6, (1-v)/6]
    c_squared = v*v/12
    lower = upper = 0
    for m in range(n+1):
        for j in range(m+1):
            for k in range(n-m+1):
                # j and k count negative-Z flags among the ones and zeros of x.
                mult = comb(n, m)*comb(m, j)*comb(n-m, k)
                z = B[0]**(n-m-k)*B[1]**k
                a = A[0]**(m-j)*A[1]**j*z
                ap = A[1]**(m-j)*A[0]**j*z
                b = B[0]**(m-j)*B[1]**j*A[0]**(n-m-k)*A[1]**k
                p, q = entropy_bounds((a+b)/2, (a+b)/2)
                lower += mult*p
                upper += mult*q
                if m == 0:
                    intervals = [(a, a)]  # the other eigenvalue is zero
                else:
                    l, h = sqrt_bounds((a-ap)**2 + 4*z*z*c_squared**m)
                    intervals = [((a+ap+l)/4, (a+ap+h)/4), ((a+ap-h)/4, (a+ap-l)/4)]
                for left, right in intervals:
                    p, q = entropy_bounds(left, right)
                    lower -= mult*q
                    upper -= mult*p
    print("Block", n, "visibility", v, "nats", float(lower), float(upper))
    return lower, upper


if __name__ == "__main__":
    single_use()
    assert repetition(4, V)[1] < 0
    assert repetition(5, F(1659, 2000))[0] > F(1, 10000)
    lower, upper = repetition(5, V)
    lnlo, lnhi = log_bounds(F(2))
    assert lower > lnhi*F(97104, 10**8)
    assert upper < lnlo*F(97105, 10**8)
    print("Five-use coherent information at v=0.83 lies in (0.00097104, 0.00097105) bits.")
