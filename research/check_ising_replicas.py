"""Exact independent finite-geometry checks, Python standard library only."""
import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod


def dim(g):
    m = 1 << g
    return m*(m+1)//2


def pair(x, y, g):
    mask = (1 << g)-1
    return (((x >> g) & y & mask) ^ ((y >> g) & x & mask)).bit_count() % 2


def quad(q, x, g):
    return ((x >> g) & x).bit_count() % 2 ^ pair(q, x, g)


def labels(g):
    return [q for q in range(4**g) if quad(0, q, g) == 0]


def supports(g):
    spaces = {frozenset([0])}
    for _ in range(g):
        spaces = {L.union(x ^ y for y in L) for L in spaces for x in range(1, 4**g)
                  if x not in L and all(not pair(x, y, g) for y in L)}
    return [tuple(q for q in labels(g) if all(not quad(q, x, g) for x in L))
            for L in spaces]


def moments(g, t):
    ss = supports(g)
    freq = Counter(a for s in ss for a in combinations_with_replacement(s, t))
    d, m = dim(g), 2**g
    haar = F(1, comb(d+t-1, t))
    diff = F(0)
    for a in combinations_with_replacement(labels(g), t):
        multi = factorial(t)//prod(factorial(c) for c in Counter(a).values())
        weight = F(freq[a]*multi, len(ss)*m**t)
        diff += abs(weight-haar)
        if t == 3 and g >= 2:
            forbidden = pair(a[0]^a[1], a[0]^a[2], g)
            assert (weight < haar) == bool(forbidden)
    return diff/2


def allowed(g, t):
    p = {0: F(1)}
    for j in range(1, t):
        out = Counter()
        for r, v in p.items():
            out[r] += v*F(2**r+j, dim(g)+j)
            if r < g:
                out[r+1] += v*F(2**r*(dim(g-r)-1), dim(g)+j)
        p = out
    return sum(p.values())


class TestReplicas(unittest.TestCase):
    def test_supports(self):
        for g in (1, 2, 3):
            ss = supports(g)
            self.assertEqual(len(set(ss)), prod(2**i+1 for i in range(1,g+1)))
            self.assertTrue(all(len(s) == 2**g for s in ss))

    def test_dephasing(self):
        for g in (1, 2, 3):
            for t in (2, 3):
                sig = [tuple(sum(quad(q, u, g) for q in a) % 8 for u in range(1, 4**g))
                       for a in combinations_with_replacement(labels(g), t)]
                self.assertEqual(len(set(sig)), len(sig))

    def test_distances(self):
        for g in (1, 2, 3):
            m, d = 2**g, dim(g)
            self.assertEqual(moments(g, 1), 0)
            self.assertEqual(moments(g, 2), F(1,m)-F(2,d+1))
            pred = F((d-1)*m*m, 4*(d+1)*(d+2))
            self.assertEqual(moments(g, 3), pred if g >= 2 else F(3,20))
            self.assertEqual(1-allowed(g, 3), pred)

    def test_higher(self):
        for g, t in product((1,2), (4,5)):
            q = labels(g)
            raw = list(combinations_with_replacement(q, t))
            good = sum(all(not pair(x^a[0], y^a[0], g) for x in a for y in a) for a in raw)
            self.assertEqual(allowed(g, t), F(good, len(raw)))


if __name__ == "__main__":
    for g in [2, 3, 5, 10, 20]:
        print(g, float(F(1,2**g)-F(2,dim(g)+1)), *[float(1-allowed(g,t)) for t in (3,4,5)])
    unittest.main()
