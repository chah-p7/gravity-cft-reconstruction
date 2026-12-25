"""Fourier checks for the marked half-turn trace. Requires NumPy."""
import unittest
import numpy as np


def operators(N, theta=np.pi, epsilon=0.0, free=False):
    # The retained modes are closed under n -> -1-n at theta=pi.
    n = np.arange(-N, N)
    d = n[:, None] - n[None, :]
    ham = np.diag((n + theta / (2*np.pi))**2).astype(complex)
    if not free:
        ham += 1.5*(np.abs(d) == 2)
        ham += -0.4j*((d == 4)*1.0 - (d == -4))
    W = -0.5j*((d == 1)*1.0 - (d == -1))
    return n, ham + epsilon*W, W


def predictions(N):
    n, H, W = operators(N)
    E, U = np.linalg.eigh(H)
    even = n % 2 == 0
    _, V = np.linalg.eigh(H[np.ix_(even, even)])
    p = np.zeros(len(n), complex)
    p[even] = V[:, 0]
    q = p[::-1].conj()
    v = np.vdot(p, (n+0.5)*p).real/np.pi
    m = abs(np.vdot(q, W@p))
    return E[0], v, m


def trace_ratio(N, beta, x):
    n, H, _ = operators(N, np.pi+x/beta)
    e = np.linalg.eigvalsh(H)
    weights = np.exp(-beta*(e-e.min()))
    even = n % 2 == 0
    a, b = (np.linalg.eigvalsh(H[np.ix_(idx, idx)]) for idx in (even, ~even))
    return (np.exp(-beta*(a-e.min())).sum()-np.exp(-beta*(b-e.min())).sum())/weights.sum()


class FluxTests(unittest.TestCase):
    def test_free(self):
        n, H, _ = operators(12, 0.7, free=True)
        self.assertAlmostEqual(np.linalg.eigvalsh(H)[0], (0.7/(2*np.pi))**2)

    def test_pairing_and_zero(self):
        n, H, _ = operators(20)
        self.assertTrue(np.allclose(H, H[::-1, ::-1].conj()))
        e = np.linalg.eigvalsh(H)
        np.testing.assert_allclose(e[::2], e[1::2], atol=1e-10)
        for beta in [0.05, 1, 20]:
            self.assertAlmostEqual(trace_ratio(20, beta, 0), 0, places=9)

    def test_cusp(self):
        E, v, _ = predictions(20)
        self.assertGreater(v, 0)
        h = 1e-4
        for s in [-1, 1]:
            g = np.linalg.eigvalsh(operators(20, np.pi+s*h)[1])[0]
            self.assertAlmostEqual((E-g)/h, v, delta=2e-5)

    def test_inverse(self):
        E, v, _ = predictions(32)
        levels = np.linalg.eigvalsh(operators(32)[1])[::2]
        errors = []
        for N in (4, 8, 12, 16, 20):
            mu = (np.arange(1, N)+0.5)**2
            v_N = (0.25-E)/(2*np.cosh(np.pi*np.sqrt(-E))) * np.prod((mu-E)/(levels[1:N]-E))
            errors.append(abs(v_N-v))
        self.assertLess(errors[-1], 3e-6)
        self.assertLess(errors[-1], errors[0])

    def test_gap(self):
        _, v, m = predictions(20)
        self.assertGreater(m, 0.01)
        for h, eps in [(0,1e-3), (0.002,-0.001)]:
            e = np.linalg.eigvalsh(operators(20, np.pi+h, eps)[1])
            self.assertAlmostEqual(e[1]-e[0], 2*np.hypot(v*h, m*eps), delta=2e-7)

    def test_scaling(self):
        _, v, _ = predictions(20)
        for x in (-10, 10):
            self.assertAlmostEqual(trace_ratio(20, 1000, x), -np.tanh(v*x), delta=1e-5)


if __name__ == "__main__":
    for N in (8, 12, 20, 32):
        print("N, energy, slope, coupling:", N, *predictions(N))
    print("ratio:", trace_ratio(20, 1000, 10))
    unittest.main()
