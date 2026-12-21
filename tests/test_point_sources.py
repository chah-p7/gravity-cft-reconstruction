"""Finite exact checks for point sources, BV contact terms and free fields.

Run with python -B tests/test_point_sources.py.  All polynomials use exponent
tuples.  No differentiation, contraction or Gaussian elimination truncates
the intermediate result to the finite list of test inputs.
"""
import unittest
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial


def shift(a, i, n):
    return a[:i] + (a[i] + n,) + a[i+1:]


def terms(pairs):
    result = {}
    for key, value in pairs:
        result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value}


def add(*polys):
    return terms(pair for p in polys for pair in p.items())


def mul(p, q):
    return terms((tuple(i+j for i, j in zip(a, b)), u*v)
                 for a, u in p.items() for b, v in q.items())


def dx(p, i):
    return {shift(a, i, -1): v*a[i] for a, v in p.items() if a[i]}


def rank(rows):
    pivots = {}
    for row in rows:
        v = {j: x for j, x in row.items() if x}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = {j: Q(x, v[i]) for j, x in v.items()}
                break
            v = add(v, {j: -v[i]*x for j, x in pivots[i].items()})
    return len(pivots)


def koszul(v, wedge):
    # On delta derivatives p^a times an exterior basis (encoded by a mask),
    # d = -sum dp_i wedge d/dp_i, h = -sum p_i contraction_i.
    def images():
        for (a, mask), c in v.items():
            for i, n in enumerate(a):
                bit = 1 << i
                if bool(mask & bit) == wedge or (wedge and not n):
                    continue
                sign = (-1)**bin(mask & (bit-1)).count("1")
                b = shift(a, i, -1 if wedge else 1)
                yield (b, mask ^ bit), -sign*c*(n if wedge else 1)
    return terms(images())


class PointSourceTests(unittest.TestCase):
    def test_koszul_contraction(self):
        for a in product(range(3), repeat=3):
            for mask in range(8):
                v = {(a, mask): 1}
                dv, hv = koszul(v, True), koszul(v, False)
                self.assertFalse(koszul(dv, True))
                total = add(koszul(hv, True), koszul(dv, False))
                weight = sum(a) + bin(mask).count("1")
                self.assertEqual(total, {(a, mask): weight} if weight else {})

    def test_green_multipoles_four_dimensions(self):
        # The derivative of order a of 1/r^2 has numerator p[a] over
        # (r^2)^(|a|+1). Check the trace relations and the actual image rank.
        zero = (0,)*4
        r2 = {shift(zero, i, 2): 1 for i in range(4)}
        p = {zero: {zero: 1}}
        for n in range(1, 6):
            new = {}
            for a in p:
                if sum(a) != n-1:
                    continue
                for i in range(4):
                    b = shift(a, i, 1)
                    value = add(mul(r2, dx(p[a], i)),
                                {shift(m, i, 1): -2*n*c for m, c in p[a].items()})
                    self.assertEqual(new.setdefault(b, value), value)
            p.update(new)
            self.assertEqual(rank(new.values()), (n+1)**2)
            for a in p:
                if sum(a) == n-2:
                    self.assertFalse(add(*(p[shift(a, i, 2)] for i in range(4))))

    def test_quartic_contact(self):
        # Variables x, hbar. Eliminate x^(k+3) using D(x^k xi).
        def D(f):
            return add(mul({(0, 1): 1}, dx(f, 0)), mul({(3, 0): -1}, f))

        def reduce_bv(f):
            while any(k >= 3 for k, j in f):
                k, j = max(f)
                f = add(f, D({(k-3, j): f[k, j]}))
            return f

        self.assertEqual(reduce_bv({(3, 0): 1}), {})
        self.assertEqual(reduce_bv({(4, 0): 1}), {(0, 1): 1})
        for n in range(12):
            # The corrected action x^3 - hbar*d/dx annihilates the Ward class.
            corrected = terms([((n+3, 0), 1), ((n-1, 1), -n)])
            self.assertFalse(reduce_bv(corrected))

    def test_quantum_koszul_flatness(self):
        # x, y, hbar. The non-gradient perturbation T_x -> T_x + y
        # gives the nonzero commutator hbar, detecting the sign convention.
        W = {(2, 1, 0): 1, (1, 3, 0): 1}
        for perturb in (0, 1):
            A = [add(dx(W, 0), {(0, 1, 0): perturb}), dx(W, 1)]

            def T(i, p):
                return add(mul(A[i], p), mul({(0, 0, 1): -1}, dx(p, i)))

            for m, n in product(range(4), repeat=2):
                f = {(m, n, 0): 1}
                self.assertEqual(T(0, T(1, f)),
                                 add(T(1, T(0, f)), {(m, n, 1): perturb}))

    def test_wick_coefficients_from_oscillator(self):
        # a = d/dx, a^dagger = x. Compare direct operator composition
        # with the k-pair formula on polynomial states (hbar = 1).
        def normal(m, state):
            out = {}
            for j in range(m+1):
                out = add(out, mul({(m-j,): comb(m, j)}, state))
                state = dx(state, 0)
            return out

        for m, n, l in product(range(5), repeat=3):
            state = {(l,): 1}
            lhs = normal(m, normal(n, state))
            rhs = add(*(mul({(0,): comb(m, k)*comb(n, k)*factorial(k)},
                            normal(m+n-2*k, state)) for k in range(min(m, n)+1)))
            self.assertEqual(lhs, rhs)

    def test_reflection_positive_gaussian(self):
        # Two oscillator frequencies 1, 2. Time units log(2). Compare Wick
        # moments of reflected polynomials with a positive spectral sum.
        def moment(fields):
            if not fields:
                return Q(1)
            (w, t), rest = fields[0], fields[1:]
            return sum(Q(1, 2*w*2**(w*abs(t-s))) * moment(rest[:i]+rest[i+1:])
                       for i, (v, s) in enumerate(rest) if w == v)

        # Each term is a tuple of (frequency, positive time) pairs.
        x, y, z = (1, 1), (2, 1), (1, 2)
        states = [(), (x,), (y,), (x, x), (x, y), (y, y), (z,)]

        def gram(t):
            return [[moment(tuple((w, -s) for w, s in f) +
                            tuple((w, s+t) for w, s in g)) for g in states]
                    for f in states]

        # Spectral columns (vacuum, x, y, xx, xy, yy). Include the
        # disconnected vacuum parts of x^2, y^2 and one redundant state.
        spectrum = [
            (0, Q(1), [1, 0, 0, Q(1, 2), 0, Q(1, 4), 0]),
            (1, Q(1, 8), [0, 1, 0, 0, 0, 0, Q(1, 2)]),
            (2, Q(1, 64), [0, 0, 1, 0, 0, 0, 0]),
            (2, Q(1, 32), [0, 0, 0, 1, 0, 0, 0]),
            (3, Q(1, 512), [0, 0, 0, 0, 1, 0, 0]),
            (4, Q(1, 2048), [0, 0, 0, 0, 0, 1, 0]),
        ]
        for t in range(4):
            G = gram(t)
            for i, j in product(range(len(states)), repeat=2):
                self.assertEqual(G[i][j], sum(c*v[i]*v[j]/2**(e*t)
                                              for e, c, v in spectrum))
            self.assertEqual(rank(dict(enumerate(r)) for r in G), 6)

    def test_higher_derivative_negative_direction(self):
        # At a fixed spatial momentum the two frequencies are 1 and 2.
        # Positive-time sources at log(2), 2 log(2) have coefficients
        # (1,-2), killing the first Laplace transform only. Delta sources
        # may be approximated by identical translated positive-time bumps.
        def kernel(i, j, w):
            return Q(1, 2*w*2**(w*(i+j)))

        def form(cov):
            weights = {1: 1, 2: -2}
            return sum(a*b*cov(i, j) for i, a in weights.items()
                       for j, b in weights.items())

        self.assertEqual(form(lambda i, j: kernel(i, j, 1)), 0)
        self.assertEqual(form(lambda i, j: kernel(i, j, 2)), Q(1, 256))
        self.assertEqual(form(lambda i, j:
                              (kernel(i, j, 1) - kernel(i, j, 2))/3),
                         -Q(1, 768))


if __name__ == "__main__":
    unittest.main()
