"""Direct Bell-test contractions for overlapping decoders. Requires NumPy."""
import numpy as np


def check(k, b, d, e, v):
    # v has axes output, environment, data, memory.
    vv = v.reshape(k*e, b*d)
    assert np.allclose(vv.conj().T @ vv, np.eye(b*d))
    tb = np.einsum('iebm,xc->exibcm', v, np.eye(b)).reshape(e*b, -1)
    tc = np.einsum('iecm,xb->xeibcm', v, np.eye(b)).reshape(b*e, -1)
    t = np.vstack([tb, tc])/np.sqrt(k)
    val = np.linalg.eigvalsh(t @ t.conj().T)[-1]
    assert val <= 1+d/k+1e-10
    return val


rng = np.random.default_rng(1520)
for b, d in [(2, 1), (2, 2), (3, 2), (1, 4)]:
    k = b*d
    val = check(k, b, d, 1, np.eye(k).reshape(k, 1, b, d))
    assert np.isclose(val, 1+d/k)
    if d > 1:
        assert val > 1+1/k
for k, b, d, e in [(3, 3, 2, 2), (5, 2, 3, 3), (7, 4, 2, 2)]:
    for _ in range(12):
        x = rng.normal(size=(k*e, b*d, 2))
        q, _ = np.linalg.qr(x[..., 0]+1j*x[..., 1])
        check(k, b, d, e, q.reshape(k, e, b, d))
print("Overlapping Bell tests passed for four exact cases and 36 random isometries.")
