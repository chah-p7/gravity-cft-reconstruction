"""Exact finite checks for notes/derived-stack-bv-trace.md.

No third-party dependencies. Polynomials use (hbar degree, x degree) keys.
"""
from fractions import Fraction
from itertools import permutations, product
import unittest


def add(*polys):
    result = {}
    for poly in polys:
        for key, value in poly.items():
            result[key] = result.get(key, 0) + value
    return {k: v for k, v in result.items() if v}


def truncate(poly, n):
    return {k: v for k, v in poly.items() if k[0] < n and v}


def differential(poly, n, mass=1):
    # (hbar*d/dx - mass*x) on the coefficient of the odd generator.
    return truncate(add(
        {(a+1, b-1): b*c for (a, b), c in poly.items() if b},
        {(a, b+1): -mass*c for (a, b), c in poly.items()}), n)


def contract(poly, n):
    result = {}
    for (a, b), c in poly.items():
        # -r (1 + hbar*T + ...) where T=d/dx r.
        while b and a < n:
            result = add(result, {(a, b-1): -c})
            if b < 2:
                break
            a, b, c = a+1, b-2, c*(b-1)
    return result


def moment(b):
    if b % 2:
        return 0
    val = 1
    for i in range(1, b, 2):
        val *= i
    return val


def project(poly, n):
    return truncate(add(*({(a+b//2, 0): c*moment(b)}
                          for (a, b), c in poly.items())), n)


def rank(rows):
    """Sparse row reduction over the rationals."""
    pivots = {}
    for row in rows:
        row = {i: Fraction(c) for i, c in row.items() if c}
        while row:
            i = min(row)
            if i not in pivots:
                pivots[i] = {j: c / row[i] for j, c in row.items()}
                break
            row = add(row, {j: -row[i]*c for j, c in pivots[i].items()})
    return len(pivots)


def compose(g, h):
    return tuple(g[i] for i in h)


def inverse(g):
    return tuple(g.index(i) for i in range(len(g)))


def multiply(x, y):
    # In k^S crossed with G, (e_i u_g)(e_j u_h) = delta_{i,g(j)} e_i u_{gh}.
    i, g = x
    j, h = y
    return {(i, compose(g, h)): 1} if i == g[j] else {}


class StackBV(unittest.TestCase):
    def test_tor_transition(self):
        # Kernel of hbar^m on R_n is hbar^(n-m) R_n. The reduction
        # R_{n+1} -> R_n acts by hbar in coordinates of that kernel.
        for m in range(1, 6):
            for n in range(m+1, m+5):
                for j in range(m):
                    power = n+1-m+j
                    image = power-(n-m) if power < n else None
                    self.assertEqual(image, j+1 if j+1 < m else None)
                    self.assertEqual(truncate({(j+m, 0): 1}, m), {})

    def test_gaussian_deformation_retract(self):
        for n in range(1, 7):
            for a, b in product(range(n), range(22)):
                f = {(a, b): 1}
                self.assertEqual(add(differential(contract(f, n), n),
                                     project(f, n)), f)
                self.assertEqual(contract(differential(f, n), n), f)
                self.assertEqual(project(differential(f, n), n), {})
                self.assertEqual(truncate(contract(f, n+1), n), contract(f, n))

    def test_contact_and_no_normalization(self):
        for n in range(2, 7):
            for mass in (0, 1):
                for b in range(10):
                    dx = differential({(0, b+1): 1}, n, mass)
                    d = differential({(0, b): 1}, n, mass)
                    self.assertEqual(add(dx, {(a, i+1): -c for (a, i), c in d.items()}),
                                     {(1, b): 1})
            self.assertEqual(differential({(0, 1): 1}, n, 0), {(1, 0): 1})
            self.assertEqual(project({(0, 1): 1}, n), {})
            self.assertEqual(project({(0, 2): 1}, n), {(1, 0): 1})

    def test_independent_pairs(self):
        terms = {(0, 2, 2): 4, (1, 4, 2): -5, (0, 0, 6): 3,
                 (0, 3, 2): 11, (2, 0, 2): 7}

        def first(i):
            return add(*({(a+xy[i]//2, xy[1-i]): c*moment(xy[i])}
                         for (a, *xy), c in terms.items()))

        for n in range(1, 7):
            left, right = (project(truncate(first(i), n), n) for i in (0, 1))
            self.assertEqual(left, right)
            self.assertEqual(left, truncate({(2, 0): 4, (3, 0): 52, (4, 0): -15}, n))

    def test_crossed_product_and_inertia(self):
        # Two independent HH_0 computations. The trivial action sees
        # three conjugacy classes, the transitive action two stabilizer classes.
        group = list(permutations(range(3)))
        for points, expected in ((range(1), 3), (range(3), 2)):
            basis = list(product(points, group))

            def act(g, i):
                return g[i] if len(points) > 1 else i

            def mul(x, y):
                if len(points) > 1:
                    return multiply(x, y)
                return {(0, compose(x[1], y[1])): 1}

            rows = (add(mul(x, y), {k: -c for k, c in mul(y, x).items()})
                    for x, y in product(basis, repeat=2))
            quotient = len(basis) - rank(rows)
            orbits = {min((act(h, i), compose(compose(h, g), inverse(h)))
                          for h in group)
                      for i, g in basis if act(g, i) == i}
            self.assertEqual(quotient, expected)
            self.assertEqual(quotient, len(orbits))

    def test_twisted_dual_numbers(self):
        # A=k[x]/x^2, g(x)=-x. In normalized Hochschild chains
        # C_q = A [x|...|x], only the first and last faces survive.
        for sign in (-1, 1):
            ranks = {}
            for q in range(1, 9):
                # Right multiplication is twisted, left multiplication ordinary.
                ranks[q] = rank([{1: sign + (-1)**q}, {}])
            self.assertEqual(2-ranks[1], 1 if sign == -1 else 2)
            for q in range(1, 8):
                self.assertEqual(2-ranks[q]-ranks[q+1], 1)


if __name__ == "__main__":
    unittest.main()
