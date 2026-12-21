"""Exact low-genus checks of the AdS-inspired comparison and orbit counts."""

from fractions import Fraction as Q
from math import comb, prod
import unittest


def lagrangians(g):
    """Build isotropic subspaces by extending every basis one vector at a time."""
    mask = (1 << g) - 1

    def pairing(x, y):
        return (((x & mask) & (y >> g)).bit_count()
                + ((y & mask) & (x >> g)).bit_count()) % 2

    spaces = {frozenset([0])}
    for _ in range(g):
        spaces = {
            sub.union(x ^ y for y in sub)
            for sub in spaces for x in range(1, 1 << (2 * g))
            if x not in sub and all(not pairing(x, y) for y in sub)
        }
    return spaces


def spin_supports(g, spaces):
    """q(a,b) = a.b + a.u + b.v, with u.v = 0 for even spin."""
    mask = (1 << g) - 1
    even = [(u, v) for u in range(1 << g) for v in range(1 << g)
            if (u & v).bit_count() % 2 == 0]

    def vanishes(x, u, v):
        a, b = x & mask, x >> g
        return ((a & b) ^ (a & u) ^ (b & v)).bit_count() % 2 == 0

    supports = [
        frozenset(q for q in even if all(vanishes(x, *q) for x in space))
        for space in spaces
    ]
    return even, supports


def phase_count(g):
    """Enumerate mod-eight parity functions directly, without monomial inversion."""
    points = range(1, 1 << g)
    elements = {bytes(len(points))}
    for r in points:
        mask = [i for i, x in enumerate(points) if (r & x).bit_count() % 2]
        # Closure under each of the g-bit parity functions. The zero value
        # at the origin fixes the common phase.
        for old in tuple(elements):
            v = bytearray(old)
            for _ in range(7):
                for i in mask:
                    v[i] = (v[i] + 1) % 8
                if bytes(v) in elements:
                    break
                elements.add(bytes(v))
    return len(elements)


class AdSComparison(unittest.TestCase):
    def test_spin_supports(self):
        for g in (1, 2, 3):
            spaces = lagrangians(g)
            self.assertEqual(len(spaces), prod(2**j + 1 for j in range(1, g + 1)))
            even, supports = spin_supports(g, spaces)
            self.assertEqual(len(even), 2**(g - 1) * (2**g + 1))
            self.assertEqual(len(set(supports)), len(spaces))
            self.assertTrue(all(len(s) == 2**g for s in supports))
            # Uniform incidence on all spin lines in the averaged diagonal.
            self.assertEqual(len({sum(q in s for s in supports) for q in even}), 1)

    def test_orbit_factors_and_euler_obstruction(self):
        totals, factors = [], []
        for g in (1, 2, 3):
            phases = phase_count(g)
            self.assertEqual(phases, 8**g * 4**comb(g, 2) * 2**comb(g, 3))
            spaces = lagrangians(g)
            even, _ = spin_supports(g, spaces)
            totals.append(len(spaces) * phases)
            factors.append(Q(totals[-1], len(even)))
        self.assertEqual(totals, [24, 3840, 8847360])
        self.assertEqual(factors, [8, 384, 245760])
        a, b, c = factors
        self.assertEqual(b*b/a, 18432)
        self.assertEqual(a*c/(b*b), Q(40, 3))

    def test_square_torus_error_margin(self):
        lo = Q(1090507732665, 10**12)
        hi = lo + Q(1, 10**12)
        self.assertTrue(lo**8 < 2 < hi**8)
        eps = Q(36, 100000)

        def coefficients(r):
            return r*r*(r+1)**2/4, r*r/2, r*r*(r-1)**2/4

        a, b, d = coefficients(lo)
        upper = sum(coefficients(hi))
        _, high_b, high_d = coefficients(hi)
        self.assertGreater(2*a, upper + eps)
        self.assertGreater(a + 2*b, upper + eps)
        self.assertGreater(d, eps)
        self.assertGreater(b - 244*high_d, eps)
        self.assertGreater(245*d - high_b, eps)

    def test_ising_null_vector_exponents(self):
        for h, channels in [(Q(1, 16), (0, Q(1, 2))), (Q(1, 2), (0, Q(5, 3)))]:
            kappa = 3 / (2 * (2*h + 1))
            for channel in channels:
                s = channel - 2*h
                self.assertEqual(kappa*s*(s-1) + s - h, 0)

    def test_sphere_gram_and_heat_deficit(self):
        # A repeated preparation along (1,1,0) makes the Gram matrix singular.
        # The visible plane is spanned by (1,1,0) and (0,0,1).
        states = [(1, 1, 0), (1, 1, 0), (0, 0, 1)]
        heat = (Q(1), Q(1, 4), Q(1, 9))
        inverse = [[Q(1, 8), Q(1, 8), 0],
                   [Q(1, 8), Q(1, 8), 0],
                   [0, 0, 1]]
        kernel = [[sum(x*y*t for x, y, t in zip(v, w, heat))
                   for v in states] for w in states]
        visible = sum(inverse[i][j]*kernel[j][i] for i in range(3) for j in range(3))
        self.assertEqual(sum(heat) - visible, (heat[0] + heat[1])/2)


if __name__ == "__main__":
    unittest.main()
