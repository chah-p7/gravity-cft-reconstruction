"""Exact checks for the finite examples. Run with python -m unittest discover -s tests."""

from fractions import Fraction as F
from itertools import permutations
from math import factorial
import unittest


def cycle_count(p):
    seen = set()
    count = 0
    for i in range(len(p)):
        if i not in seen:
            count += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return count


def alternating_norm(n, mass):
    # Evaluate the reflected permutation diagrams before using the closed formula.
    total = F(0)
    for p in permutations(range(n)):
        cycles = cycle_count(p)
        total += (-1) ** (n - cycles) * mass**cycles
    return total / factorial(n)


def su2_s_entry(k, i, j):
    # sin(pi*r/(k+2)), dropping the common positive normalization.
    # On [0, pi/2] sine is injective, so this pair compares entries exactly.
    h = k + 2
    r = ((i + 1) * (j + 1)) % (2 * h)
    if r in (0, h):
        return (0, 0)
    sign = 1 if r < h else -1
    r %= h
    return sign, min(r, h - r)


def weight(k, i):
    return F(i * (i + 2), 4 * (k + 2))


def trace_on_level_two(spectrum, power):
    return sum(multiplicity * eigenvalue**power
               for multiplicity, eigenvalue in spectrum)


class SewingChecks(unittest.TestCase):
    def test_cylinder_mass(self):
        for d in [F(0), F(1), F(2), F(5), F(3, 2), F(7, 3)]:
            expected = F(1)
            for n in range(1, 7):
                expected *= (d - n + 1) / n
                self.assertEqual(alternating_norm(n, d), expected)
        self.assertEqual(alternating_norm(3, F(3, 2)), F(-1, 16))

    def test_su2_level_six(self):
        k = 6
        labels = range(k + 1)
        permutation = [i if i % 2 == 0 else k - i for i in labels]
        self.assertEqual(permutation, [0, 5, 2, 3, 4, 1, 6])
        self.assertEqual(sum(i == permutation[i] for i in labels), 5)
        for i, a in enumerate(permutation):
            # The central-charge shift in the T phases cancels.
            self.assertEqual((weight(k, i) - weight(k, a)).denominator, 1)
            for j, b in enumerate(permutation):
                self.assertEqual(su2_s_entry(k, i, j), su2_s_entry(k, a, b))

    def test_ade_ranks_through_300(self):
        exceptions = {10: 6, 16: 7, 28: 8}
        for k in range(1, 301):
            ranks = [k + 1]
            if k >= 4 and k % 2 == 0:
                ranks.append(k // 2 + 2)
            if k in exceptions:
                ranks.append(exceptions[k])
            self.assertEqual(len(ranks), len(set(ranks)), k)

    def test_genus_five_casimir_witness(self):
        # Gaberdiel--Volpato, arXiv:0903.4107, equation (3.5).
        spin = [(1, 0), (496, 60), (527, 64), (35960, 112), (32768, 124)]
        e8_pair = [(2, 0), (2 * 248, 60), (2 * 3875, 96), (248**2, 120)]
        delta = [trace_on_level_two(spin, p) - trace_on_level_two(e8_pair, p)
                 for p in range(5)]
        self.assertEqual(delta, [0, 0, 0, 0, 2_559_836_160])


if __name__ == "__main__":
    unittest.main()
