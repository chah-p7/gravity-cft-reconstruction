"""Arithmetic witnesses for notes/relative-spf.md. No external packages."""

from fractions import Fraction as Q
from itertools import product
import unittest


def normal_form(a, b, c, d):
    a, b, c, d = map(Q, (a, b, c, d))
    det = a * c - b * b
    if not det:
        raise ValueError("singular kinetic form")
    u, v = (c * c - b * d) / det, (a * d - b * c) / det
    return a, b - a * v / 2, u + v * v / 4, v


def moments(a, b0, kappa, v):
    # In A = Q[r]/(r^2 - kappa), compute tau((r + v/2)^j), j=0..3.
    x, y, shift = Q(1), Q(0), Q(v) / 2
    values = []
    for _ in range(4):
        values.append(a * x + b0 * y)
        x, y = x * shift + kappa * y, x + y * shift
    return tuple(values)


class CartanChecks(unittest.TestCase):
    def test_moment_inverse_and_determinant(self):
        signs = set()
        for args in product(range(-2, 3), repeat=4):
            a, b, c, d = args
            det = a * c - b**2
            if not det:
                with self.assertRaises(ValueError):
                    normal_form(*args)
                continue
            aa, b0, kappa, v = normal_form(*args)
            self.assertEqual(args, moments(aa, b0, kappa, v))
            self.assertEqual(det, aa**2 * kappa - b0**2)
            signs.add((kappa > 0) - (kappa < 0))
        self.assertEqual(signs, {-1, 0, 1})

    def test_shifted_equations(self):
        # Coefficients of [e,e] in R and T from the unshifted field equations.
        for args in product(range(-2, 3), repeat=4):
            a, b, c, d = args
            det = a * c - b**2
            if not det:
                continue
            curvature = Q(b * d - c * c, 2 * det)
            torsion = Q(b * c - a * d, 2 * det)
            _, _, kappa, v = normal_form(*args)
            h = v / 2
            self.assertEqual(torsion + h, 0)
            self.assertEqual(curvature + h * torsion + h * h / 2, -kappa / 2)

    def test_classical_solution_does_not_fix_pairing(self):
        kappa = Q(-1)
        x = moments(0, 1, kappa, 0)
        y = moments(1, 1, kappa, 0)
        self.assertNotEqual(x, y)
        self.assertEqual(normal_form(*x)[2:], normal_form(*y)[2:])

    def test_second_order_obstruction(self):
        # Truncate at epsilon^3. The coefficient of epsilon^2 in
        # (epsilon + b epsilon^2)^2 is independent of the proposed correction.
        for b in range(-3, 4):
            alpha = (0, 1, b)
            square = [sum(alpha[i] * alpha[n - i] for i in range(n + 1))
                      for n in range(3)]
            self.assertEqual(square[:2], [0, 0])
            self.assertEqual(square[2], 1)


if __name__ == "__main__":
    unittest.main()
