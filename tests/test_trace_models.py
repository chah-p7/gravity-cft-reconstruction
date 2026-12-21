"""Exact checks in finite models. Run with python tests/test_trace_models.py."""
import unittest
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial

G = list(permutations(range(3)))


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in range(3))


def boundary(chain):
    if len(chain) == 1:
        return
    for i in range(len(chain) - 1):
        yield (-1)**i, chain[:i] + (mul(*chain[i:i+2]),) + chain[i+2:]
    yield (-1)**(len(chain)-1), (mul(chain[-1], chain[0]),) + chain[1:-1]


def split(chain):
    for a in G:
        yield Q(1, 6), (a, mul(inv(a), chain[0])) + chain[1:]


def wick(n):
    return 0 if n % 2 else factorial(n) // (2**(n//2) * factorial(n//2))


class TraceTests(unittest.TestCase):
    def test_contraction(self):
        # Normalized point masses form the group algebra basis.
        for size in range(1, 4):
            for chain in product(G, repeat=size):
                coeff = {chain: -1}
                for first, second in [(split, boundary), (boundary, split)]:
                    for x, u in first(chain):
                        for y, v in second(u):
                            coeff[v] = coeff.get(v, 0) + x*y
                if size == 1:
                    for a in G:
                        v = (mul(inv(a), mul(chain[0], a)),)
                        coeff[v] = coeff.get(v, 0) + Q(1, 6)
                self.assertFalse(any(coeff.values()))

    def test_handles(self):
        # The test uses central weights, not a Lie group heat spectrum.
        def kernel(u):
            fixed = sum(i == a for i, a in enumerate(u))
            sign = -1 if fixed == 1 else 1
            return 1 + Q(1, 2)*sign + Q(2, 3)*(fixed-1)

        comm = [mul(mul(a, b), mul(inv(a), inv(b))) for a, b in product(G, repeat=2)]
        for h in range(3):
            def word(seq):
                u = G[0]
                for v in seq:
                    u = mul(u, v)
                return u
            value = sum(kernel(word(s)) for s in product(comm, repeat=h)) / 36**h
            self.assertEqual(value, 1 + Q(1, 2) + Q(2)**(2-2*h)/3)

    def test_quartic_ward(self):
        # Formal perturbation coefficients for exp(-g He_4/24).
        def moment(n, k):
            if k < 0:
                return 0
            if k == 0:
                return wick(n)
            return -(moment(n+4, k-1) - 6*moment(n+2, k-1)
                     + 3*moment(n, k-1)) * Q(1, 24*k)
        for k in range(5):
            for n in range(1, 10):
                self.assertEqual(n*moment(n-1, k), moment(n+1, k) +
                                 Q(1, 6)*(moment(n+3, k-1)-3*moment(n+1, k-1)))


if __name__ == "__main__":
    unittest.main()
