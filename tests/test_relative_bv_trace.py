"""Finite checks for proofs/03-relative-trace.md. Python standard library only."""
import itertools as it
import unittest
from collections import Counter
from fractions import Fraction

G = tuple(it.permutations(range(3)))
one = (0, 1, 2)


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in one)


def left(a, v):
    y, g = v
    return mul(a, y), mul(a, g)


def right(v, b):
    y, g = v
    return y, mul(g, b)


def diagonal(a, v):
    return right(left(a, v), inv(a))


def orbit(v):
    return diagonal(inv(v[0]), v)[1]


def bar_change(v, word):
    for a in reversed(word):
        v = left(a, v)
    return v, word


def face(v, word, i, group=False):
    if i == 0:
        first = (diagonal(inv(word[0]), v) if group else right(v, word[0]))
        return first, word[1:]
    if i == len(word):
        return (v if group else left(word[-1], v)), word[:-1]
    return v, word[:i-1] + (mul(word[i-1], word[i]),) + word[i+1:]


def remove(indices, j):
    if j not in indices:
        return 0, ()
    return (-1)**indices.index(j), tuple(i for i in indices if i != j)


def fourier(n, xi):
    sign, form = 1, tuple(range(n))
    for i in reversed(xi):
        s, form = remove(form, i)
        sign *= s
    return sign, form


class RelativeTrace(unittest.TestCase):
    def test_fourier_intertwines_each_derivative(self):
        # Test an arbitrary coefficient derivative in direction j.
        for n in range(1, 7):
            for a in range(n + 1):
                for xi in it.combinations(range(n), a):
                    sign, form = fourier(n, xi)
                    for j in range(n):
                        s, rest = remove(xi, j)
                        if not s:
                            self.assertIn(j, form)
                            continue
                        u, expected = fourier(n, rest)
                        self.assertEqual(tuple(sorted((j,) + form)), expected)
                        self.assertEqual(sign * (-1)**sum(i < j for i in form), s*u)

    def test_homogeneous_bar_faces(self):
        for v in it.product(G, repeat=2):
            for q in (1, 2, 3):
                for word in it.product(G, repeat=q):
                    for i in range(q+1):
                        self.assertEqual(bar_change(*face(v, word, i)),
                                         face(*bar_change(v, word), i, group=True))

    def test_descent_and_integral_on_free_quotient(self):
        # Functions on Y x Gamma, Y = S3. Periodization is a sum, not an average.
        v = {x: i*i - 7 for i, x in enumerate(it.product(G, repeat=2))}
        per = {g: sum(v[diagonal(a, (one, g))] for a in G) for g in G}
        self.assertEqual(sum(per.values()), sum(v.values()))
        for x in v:
            self.assertEqual(per[orbit(x)], sum(v[diagonal(a, x)] for a in G))

    def test_noncentral_weight_obstructs_closure(self):
        weighted = lambda v: int(v[1] == (1, 0, 2))
        class_weight = lambda v: sum(i == x for i, x in enumerate(v[1]))
        differences = set()
        for a, y, g in it.product(G, repeat=3):
            v = y, g
            self.assertEqual(class_weight(left(a, v)), class_weight(right(v, a)))
            differences.add(weighted(left(a, v)) - weighted(right(v, a)))
        self.assertEqual(differences, {-1, 0, 1})

    def test_periodization_kernel(self):
        # Finite-support rational combs on a 1/3 lattice, with period 1.
        w = {j: Fraction(j*j-1, 5) for j in range(-11, 13)}
        v = {j: w.get(j-3, 0)-w.get(j, 0) for j in range(-14, 17)}
        sums = Counter()
        for j, x in v.items():
            sums[j % 3] += x
        self.assertFalse(any(sums.values()))
        for j in range(-21, 24):
            self.assertEqual(w.get(j, 0), -sum(v.get(j-3*i, 0) for i in range(20)))

    def test_hbar_torsion_on_polynomial_jets(self):
        # h d : polynomials degree <= n+1 to one-forms degree <= n mod h^r.
        for r, n in it.product(range(1, 6), range(5)):
            basis = set(it.product(range(r), range(n+1)))
            image = {(a+1, i-1) for a in range(r-1) for i in range(1, n+2)}
            self.assertEqual(basis-image, {(0, j) for j in range(n+1)})
            self.assertTrue(all(a+1 == r or (a+1, j) in image for a, j in basis))


if __name__ == "__main__":
    unittest.main()
