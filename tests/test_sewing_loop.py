"""Finite arithmetic checks for sewing-loop-trace and gravity-trace-tests."""

from fractions import Fraction as Q
from itertools import permutations, product
import unittest


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def add(a, b):
    return [[u+v for u, v in zip(x, y)] for x, y in zip(a, b)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def supertrace(a):
    # Two even states and one odd state.
    return a[0][0]+a[1][1]-a[2][2]


def det(a):
    m = [list(map(Q, r)) for r in a]
    out = Q(1)
    for i in range(len(a)):
        k = next((k for k in range(i, len(a)) if m[k][i]), None)
        if k is None:
            return Q(0)
        if k != i:
            m[k], m[i] = m[i], m[k]
            out *= -1
        out *= m[i][i]
        for row in m[i+1:]:
            f = row[i]/m[i][i]
            for j in range(i, len(a)):
                row[j] -= f*m[i][j]
    return out


class SewingTrace(unittest.TestCase):
    def test_bfv_contraction(self):
        # Omega maps e1 to the odd vector. h is its partial inverse.
        omega = [[0, 0, 0], [0, 0, 0], [0, 1, 0]]
        h = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
        ip = [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
        self.assertEqual(add(ip, add(mm(omega, h), mm(h, omega))), eye(3))
        for a, b, c in product(range(-2, 3), repeat=3):
            k = [[a, b, 0], [0, c, 0], [0, 0, c]]
            self.assertEqual(mm(omega, k), mm(k, omega))
            self.assertEqual(supertrace(k), a)
            hk = mm(h, k)
            self.assertEqual(supertrace(add(mm(omega, hk), mm(hk, omega))), 0)

    def test_hochschild_boundary(self):
        units = [[[int((r, c) == (i, j)) for c in range(3)] for r in range(3)]
                 for i, j in product(range(3), repeat=2)]
        parity = [int(i == 2) ^ int(j == 2) for i, j in product(range(3), repeat=2)]
        for (x, a), (y, b) in product(zip(units, parity), repeat=2):
            self.assertEqual(supertrace(mm(x, y)), (-1)**(a*b)*supertrace(mm(y, x)))

    def test_formal_idempotence(self):
        # Perturb a unital matrix by a nonzero first term at formal order m.
        # The order m coefficient of K*K - K must equal that first term.
        zero = [[0, 0], [0, 0]]
        coeff = [[1, -4], [2, 1]]
        for m in range(1, 12):
            k = [eye(2)]+[zero]*(m-1)+[coeff]
            square = zero
            for i in range(m+1):
                square = add(square, mm(k[i], k[m-i]))
            self.assertEqual(square, add(coeff, k[m]))
            self.assertNotEqual(square, k[m])

    def test_finite_higher_gauge_cylinder(self):
        for order in range(2, 25):
            kernel = Q(1, order)
            boundary_volume = order
            self.assertEqual(kernel*boundary_volume*kernel, kernel)
            inertia_integral = sum(Q(1, order) for _ in range(order))
            self.assertEqual(inertia_integral, 1)
            self.assertNotEqual(inertia_integral, kernel)

    def test_regular_trace_and_uniqueness(self):
        # S3 classes: identity, transpositions, 3-cycles.
        chars = [[1, 1, 1], [1, -1, 1], [2, 0, -1]]
        sizes = [1, 3, 2]
        self.assertNotEqual(det(chars), 0)
        group = list(permutations(range(3)))
        weights = []
        for g in [group[0], (1, 0, 2), (1, 2, 0)]:
            trace = sum(tuple(g[i] for i in h) == h for h in group)
            weights.append(Q(trace, len(group)))
        self.assertEqual(weights, [1, 0, 0])
        for char in chars:
            self.assertEqual(sum(w*s*c for w, s, c in zip(weights, sizes, char))/6,
                             Q(char[0], 6))

    def test_einstein_mode_blocks(self):
        for d in range(2, 13):
            # Frequency along axis 0. Compute 2 Ric' and R' independently.
            k2 = 25
            h = [[(i+1)*(j+1) for j in range(d)] for i in range(d)]
            tr = sum(h[i][i] for i in range(d))
            s = tr-h[0][0]
            twice_ric = [[k2*(h[i][j]+(i == j == 0)*tr
                              -(i == 0)*h[0][j]-(j == 0)*h[i][0])
                          for j in range(d)] for i in range(d)]
            scalar = sum(twice_ric[i][i] for i in range(d))//2
            accel = [[-twice_ric[i][j]+Q(scalar*(i == j), d-1)
                      for j in range(d)] for i in range(d)]
            self.assertEqual(scalar, k2*s)
            self.assertEqual(accel[0][0], -Q((d-2)*k2*s, d-1))
            self.assertEqual(sum(accel[i][i] for i in range(1, d)), 0)
            for i, j in product(range(1, d), repeat=2):
                self.assertEqual(accel[0][i], 0)
                self.assertEqual(accel[i][j], -k2*(h[i][j]-Q(s*(i == j), d-1)))
            n = d+1
            self.assertEqual((d-1)*d//2-1, n*(n-3)//2)

    def test_propagation_is_not_a_projector(self):
        # cos(t|k|)=3/5, sin(t|k|)=4/5 and |k|=5.
        p = [[Q(3, 5), Q(4, 25)], [-4, Q(3, 5)]]
        self.assertEqual(det(p), 1)
        self.assertEqual(mm(p, p), [[Q(-7, 25), Q(24, 125)], [Q(-24, 5), Q(-7, 25)]])
        self.assertNotEqual(mm(p, p), p)

    def test_lapse_gauge_and_dewitt_inverse(self):
        for d in range(2, 15):
            g = [[int(i == j)-1 for i in range(d)] for j in range(d)]
            inv = [[int(i == j)-Q(1, d-1) for i in range(d)] for j in range(d)]
            self.assertEqual(mm(g, inv), eye(d))
            fp = [[int(i == j)-int(i == j+1) for j in range(d-1)]
                  for i in range(d-1)]
            self.assertEqual(det(fp), 1)
            ghost = [0]+list(range(1, d))+[0]
            self.assertEqual(sum(y-x for x, y in zip(ghost, ghost[1:])), 0)

    def test_half_line_green_kernel(self):
        for c in range(-5, 6):
            for eps in [Q(1, 2), Q(1, 7), Q(1, 101)]:
                re, im = c/(c*c+eps*eps), eps/(c*c+eps*eps)
                self.assertEqual((c*re+eps*im, c*im-eps*re), (1, 0))


if __name__ == "__main__":
    unittest.main()
