"""Exact finite checks for the loop trace and Einstein boundary symbols.

No continuum determinant, gravitational measure or UV limit is simulated.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
import unittest


def sign(j):
    return -1 if j % 2 else 1


def det(matrix):
    a = [list(map(Q, row)) for row in matrix]
    total = Q(1)
    for j in range(len(a)):
        i = next((i for i in range(j, len(a)) if a[i][j]), None)
        if i is None:
            return Q(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            total *= -1
        total *= a[j][j]
        for row in a[j+1:]:
            c = row[j] / a[j][j]
            for k in range(j, len(a)):
                row[k] -= c * a[j][k]
    return total


def torsion_squared(blocks):
    """Input pairs (degree, product of nonzero Laplace eigenvalues)."""
    return prod(Q(value) ** (-sign(j) * j) for j, value in blocks)


def doublet(j, sigma, f):
    # The two cone arrows are the column v and the row w.
    v, w = (sigma, f), (f, -sigma)
    assert sum(x*y for x, y in zip(v, w)) == 0
    middle = [[v[a]*v[b]+w[a]*w[b] for b in range(2)] for a in range(2)]
    return [(j, sum(x*x for x in v)), (j+1, det(middle)),
            (j+2, sum(x*x for x in w))]


def harmonic(j, f):
    # For f=0 both summands are omitted, but neither space is zero.
    return [(j, f*f), (j+1, f*f)] if f else []


def koszul(terms, reverse=False):
    """Two commuting variables and two exterior variables, in fixed order."""
    out = defaultdict(int)
    for (powers, bits), c in terms.items():
        for i in range(2):
            bit = 1 << i
            if bool(bits & bit) != reverse:
                continue
            count = 1 if reverse else powers[i]
            if count:
                new = list(powers)
                new[i] += 1 if reverse else -1
                parity = (bits & (bit-1)) % 2  # at most one preceding bit
                out[tuple(new), bits ^ bit] += sign(parity)*c*count
    return {key: x for key, x in out.items() if x}


def forms(terms, op):
    """B or contraction by d/dx wedge d/dy on polynomial forms."""
    out = defaultdict(Q)
    for (a, b, bits), c in terms.items():
        if op == "i":
            if bits == 3:
                out[a, b, 0] += c
        else:
            if a and not bits & 1:
                out[a-1, b, bits | 1] += a*c
            if b and not bits & 2:
                out[a, b-1, bits | 2] += sign(bits & 1)*b*c
    return {key: x for key, x in out.items() if x}


def add(*pairs):
    out = defaultdict(Q)
    for k, terms in pairs:
        for label, value in terms.items():
            out[label] += k*value
    return {key: x for key, x in out.items() if x}


class LoopBV(unittest.TestCase):
    def test_torsion_by_spectral_cut(self):
        harmonics = [(-1, -1), (0, 1), (2, 1), (5, 1)]
        for z in [Q(0), Q(2, 5), Q(-1), Q(1)]:
            blocks = []
            expected = Q(1)
            for j, u in harmonics:
                f = 1-z*u
                blocks.extend(harmonic(j, f))
                if f:
                    expected *= abs(f)**sign(j)
            self.assertEqual(torsion_squared(blocks), expected**2)
            for k in range(1, 24):
                blocks.extend(doublet(k % 7 - 2, Q(k, 3), 1-z*sign(k)))
                self.assertEqual(torsion_squared(blocks), expected**2)

    def test_relative_ball(self):
        for n in range(1, 30):
            self.assertEqual(torsion_squared(harmonic(n, Q(2))),
                             Q(4)**sign(n))

    def test_zero_euler_nonunit_torsion(self):
        # Rotation by pi/3 in the integral basis (1, exp(i*pi/3)).
        rot = ((0, -1), (1, 1))
        def factor(s):
            return det([[int(i == j)-s*rot[i][j] for j in range(2)]
                        for i in range(2)])
        self.assertEqual(factor(1)**2/factor(-1)**2, Q(1, 9))

    def test_fock_contraction(self):
        for a, b, bits in product(range(5), range(5), range(4)):
            v = {((a, b), bits): 1}
            self.assertFalse(koszul(koszul(v)))
            self.assertFalse(koszul(koszul(v, True), True))
            n = a+b+(bits & 1)+(bits >> 1)
            self.assertEqual(add((1, koszul(koszul(v), True)),
                                 (1, koszul(koszul(v, True)))), add((n, v)))

    def test_periodic_chain_map(self):
        u, hbar = Q(5, 3), Q(7, 2)
        def differential(x):
            bx = forms(x, "B")
            return add((u, bx), (hbar, forms(bx, "i")),
                       (-hbar, forms(forms(x, "i"), "B")))
        def trace(x):
            return x.get((0, 0, 0), 0)-hbar/u*x.get((0, 0, 3), 0)
        self.assertEqual(trace({(0, 0, 0): 1}), 1)
        self.assertEqual(differential({(1, 0, 2): 1}),
                         {(0, 0, 3): u, (0, 0, 0): hbar})
        for label in product(range(5), range(5), range(4)):
            dx = differential({label: 1})
            self.assertFalse(differential(dx))
            self.assertEqual(trace(dx), 0)

    def test_einstein_transverse_symbol(self):
        for n in range(2, 19):
            d = n-1
            # The off-diagonal entries of h are unchanged.
            matrix = [[int(i == j)-1 for j in range(d)] for i in range(d)]
            self.assertEqual(det(matrix), 2-n)

    def test_york_half_space(self):
        # Unknowns are i xi.alpha/|xi|, c and beta.
        for d in range(1, 50):
            matrix = [[2, d, 0], [2, d, -1], [-2, d-2, 1]]
            self.assertEqual(det(matrix), 4*(d-1))

    def test_flat_torus_mode_count(self):
        for n in range(3, 51):
            components = n*(n+1)//2
            exponent = n-Q(components, 2)
            self.assertEqual(exponent, -Q(n*(n-3), 4))
            self.assertEqual(exponent == 0, n == 3)
            if n == 4:
                self.assertEqual(exponent, -1)


if __name__ == "__main__":
    unittest.main()
