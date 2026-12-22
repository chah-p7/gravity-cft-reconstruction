"""Finite checks for notes/intrinsic-sewing.md. Only standard-library imports."""

from collections import Counter
from fractions import Fraction
from itertools import product
import unittest


def boundary(word):
    """Augmented Cech chains, including the empty tuple in degree -1."""
    out = Counter()
    for i in range(len(word)):
        out[word[:i] + word[i + 1:]] += (-1) ** i
    return out


def nerve_face(word, i):
    if i == 0:
        return word[1:]
    if i == len(word):
        return word[:-1]
    return word[:i - 1] + (word[i - 1] + word[i],) + word[i + 1:]


class IntrinsicSewing(unittest.TestCase):
    def test_augmented_contraction(self):
        for size in (1, 2, 3):
            for length in range(6):
                for word in product(range(size), repeat=length):
                    result = boundary((0,) + word)
                    for term, sign in boundary(word).items():
                        result[(0,) + term] += sign
                    self.assertEqual({w: c for w, c in result.items() if c}, {word: 1})

    def test_winding_faces(self):
        for length in range(2, 5):
            for word in product(range(-2, 3), repeat=length):
                for j in range(1, length + 1):
                    for i in range(j):
                        self.assertEqual(nerve_face(nerve_face(word, j), i),
                                         nerve_face(nerve_face(word, i), j - 1))
        for pair in product(range(-4, 5), repeat=2):
            self.assertEqual(sum((-1)**i * nerve_face(pair, i)[0]
                                 for i in range(3)), 0)

    def test_twisted_mapping_tori(self):
        for n in (2, 3, 4, 5, 7):
            for sign in (1, -1):
                # Representations of the mapping-torus fundamental group.
                representations = sum(
                    (t + x - t - sign*x) % n == 0 and
                    (t + y - t - sign*y) % n == 0
                    for x, y, t in product(range(n), repeat=3)
                )
                volume = Fraction(representations, n)
                holonomies = list(product(range(n), repeat=2))
                permutation = [((sign*x) % n, (sign*y) % n)
                               for x, y in holonomies]
                trace = sum(a == b for a, b in zip(holonomies, permutation))
                self.assertEqual(volume, trace)
                self.assertEqual(trace, n*n if sign == 1 else (1 if n % 2 else 4))


if __name__ == "__main__":
    unittest.main()
