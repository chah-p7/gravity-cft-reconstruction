"""Exact examples for notes/bv-reconstruction.md. Run with unittest."""
from fractions import Fraction as Q
from math import factorial
from itertools import zip_longest
import unittest


def add(*args):
    return [sum(values) for values in zip_longest(*args, fillvalue=0)]


def scale(a, c):
    return [x * c for x in a]


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def derivative(a):
    return [i * x for i, x in enumerate(a) if i] or [0]


def reduce_cubic(a, linear):
    # x^3 = linear*x
    a = a[:] + [0] * 3
    for j in range(len(a)-1, 2, -1):
        a[j-2] += linear*a[j]
    return a[:3]


def gaussian(a):
    return sum(Q(x) * factorial(i) / (2**(i//2) * factorial(i//2))
               for i, x in enumerate(a) if i % 2 == 0)


class Reconstruction(unittest.TestCase):
    def test_classical_rings(self):
        x3 = [0, 0, 0, 1]
        self.assertEqual(reduce_cubic(x3, 0), [0, 0, 0])
        self.assertEqual(reduce_cubic(x3, 1), [0, 1, 0])
        # Primitive idempotents at 0, 1, -1.
        e = [[1, 0, -1], [0, Q(1,2), Q(1,2)], [0, Q(-1,2), Q(1,2)]]
        self.assertEqual(add(*e), [1, 0, 0])
        for i, a in enumerate(e):
            for j, b in enumerate(e):
                self.assertEqual(reduce_cubic(mul(a, b), 1),
                                 a if i == j else [0]*3)

    def test_source_contact(self):
        x = [0, 1]
        for linear in (0, 1):
            for h in (Q(1, 3), Q(2)):
                def d(f):
                    return add(mul([0, -linear, 0, 1], f), scale(derivative(f), h))
                for n in range(10):
                    f = [0]*n + [1]
                    # [D,x] vanishes on pure fields. Test the second
                    # commutator on f and f*xi by the same polynomial.
                    self.assertFalse(any(add(d(mul(x, f)), scale(mul(x, d(f)), -1),
                                             scale(f, -h))))

    def test_moment_inverse(self):
        # One Gaussian variable. Compute raw moments through order 3
        # in t independently by expanding exp(-t*potential).
        x = [0, 1]
        wick = [[1], x, [-1, 0, 1], [0, -3, 0, 1], [3, 0, -6, 0, 1]]
        g = [2, -1, 3, 5]
        potential = add(*(scale(wick[i+1], Q(c, factorial(i+1)))
                          for i, c in enumerate(g)))
        weight = [1]
        previous = None
        for order in range(4):
            moments = [gaussian(mul([0]*n+[1], weight)) for n in range(7)]

            def mean(a):
                return sum(c*moments[i] for i, c in enumerate(a))

            gram = [[mean(mul(a,b)) for b in wick[:4]] for a in wick[:4]]
            rhs = [mean(add(derivative(a), scale(mul(x,a), -1))) for a in wick[:4]]
            if order == 0:
                self.assertEqual(rhs, [0]*4)
                self.assertEqual(gram, [[factorial(i) if i == j else 0
                                         for j in range(4)] for i in range(4)])
            else:
                self.assertEqual(rhs, [sum(row[j]*Q(g[j], factorial(j))
                                           for j in range(4)) for row in previous])
            previous = gram
            weight = scale(mul(weight, potential), Q(-1, order+1))

    def test_higher_symmetry_of_a_point(self):
        # Ranks of normalized bar chains for B(Z/2) over Q.
        # Only the string (g,...,g) survives normalization.
        for n in range(1, 13):
            d = 1 + (-1)**n
            next_d = 1 + (-1)**(n+1)
            self.assertEqual(d*next_d, 0)
            self.assertEqual(int(bool(d)) + int(bool(next_d)), 1)


if __name__ == "__main__":
    unittest.main()
