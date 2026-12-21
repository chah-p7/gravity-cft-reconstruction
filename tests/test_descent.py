"""Finite consistency checks for the Diff and Segal notes, using exact arithmetic."""

import unittest
from fractions import Fraction as Q
from itertools import product


def closed_amplitude(weights, genus):
    return sum(t ** (1 - genus) for t in weights)


def projector_polynomial(x, spectrum, selected):
    """Lagrange interpolation, with constant term zero, for one finite spectrum."""
    value = Q(0)
    for lam in selected:
        term = x / lam
        for mu in spectrum:
            if mu != lam:
                term *= (x - mu) / (lam - mu)
        value += term
    return value


def genus_two_norm(m, eigenvalues):
    """Evaluate the three internal edges of the reflected pants graph."""
    return sum(
        eigenvalues[i] * eigenvalues[j] * eigenvalues[k] * entry**2
        for (i, j, k), entry in m.items()
    )


class DescentTest(unittest.TestCase):
    def test_same_sphere_and_torus_different_pants_norm(self):
        first = (Q(1, 2), Q(1, 2))
        second = (Q(1, 3), Q(2, 3))
        self.assertEqual([closed_amplitude(first, g) for g in range(3)], [1, 2, 4])
        self.assertEqual(
            [closed_amplitude(second, g) for g in range(3)], [1, 2, Q(9, 2)]
        )

    def test_first_detectable_genus_can_be_arbitrarily_late(self):
        def polynomial(elementary, x):
            value = Q(0)
            for i, coefficient in enumerate(elementary):
                value = value * x + (-1)**i * coefficient
            return value

        def newton_sums(elementary):
            n = len(elementary) - 1
            values = [Q(n)]
            for degree in range(1, n):
                subtotal = sum(
                    (-1)**(i - 1) * elementary[i] * values[degree - i]
                    for i in range(1, degree)
                )
                values.append(
                    subtotal + (-1)**(degree - 1) * degree * elementary[degree]
                )
            return [elementary[-2] / elementary[-1]] + values

        for n in range(2, 13):
            # Start with roots 1,...,n. Compute elementary symmetric functions.
            e = [Q(1)] + [Q(0)] * n
            for root in range(1, n + 1):
                for j in range(root, 0, -1):
                    e[j] += root * e[j - 1]
            delta = Q(1, 10**14)
            other = e[:-2] + [(1 + delta) * x for x in e[-2:]]
            # n changes of sign give n distinct, positive real roots.
            for j in range(n + 1):
                sign_test = (-1)**(n - j) * polynomial(other, Q(2 * j + 1, 2))
                self.assertGreater(sign_test, 0)
            left, right = newton_sums(e), newton_sums(other)
            self.assertEqual(left[:n], right[:n])
            self.assertEqual(
                right[n] - left[n], (-1)**(n - 2) * (n - 1) * delta * e[n - 1]
            )

    def test_euler_factors_commute_with_both_sewings(self):
        def chi(g, n):
            return 2 - 2 * g - n

        for g, h, n, m in product(range(5), range(5), range(1, 7), range(1, 7)):
            self.assertEqual(chi(g + h, n + m - 2), chi(g, n) + chi(h, m))
            self.assertEqual(chi(g + 1, n - 1), chi(g, n + 1))

    def test_two_fourier_modes_generate_higher_modes(self):
        # W=(1,1), ad_X^2 W=(-1,-4) in the sin(1), sin(2) basis.
        w, v = (1, 1), (-1, -4)
        self.assertEqual(tuple((4 * a + b) / Q(3) for a, b in zip(w, v)), (1, 0))
        self.assertEqual(tuple(-(a + b) / Q(3) for a, b in zip(w, v)), (0, 1))
        modes = {-2, -1, 0, 1, 2}
        # Ignore the common i in the complex Witt bracket.
        for n in range(2, 100):
            for sign in (-1, 1):
                a, b = sign, n * sign
                self.assertTrue(a in modes and b in modes and b - a != 0)
                modes.add(a + b)
        self.assertEqual(modes, set(range(-100, 101)))

    def test_positive_length_spectral_filter_and_repeated_eigenvalues(self):
        spectrum = (Q(1), Q(1, 3), Q(1, 7), Q(1, 11))
        diagonal = spectrum + (Q(1, 3), Q(0))
        for mask in product((0, 1), repeat=len(spectrum)):
            selected = [x for x, keep in zip(spectrum, mask) if keep]
            filtered = [projector_polynomial(x, spectrum, selected) for x in diagonal]
            self.assertEqual(filtered, list(mask) + [mask[1], 0])

    def test_genus_two_positive_graph_fixes_the_scale(self):
        d = (Q(1, 4), Q(1, 9))
        m = {(0, 0, 1): Q(-2), (1, 0, 0): Q(3), (1, 1, 1): Q(4)}
        value = genus_two_norm(m, d)
        self.assertEqual(value, Q(13, 144) + Q(16, 729))
        self.assertGreater(value, 0)
        for r in (Q(-1), Q(1), Q(-7, 3), Q(1, 2)):
            scaled = {k: r * v for k, v in m.items()}
            self.assertEqual(genus_two_norm(scaled, d), r**2 * value)


if __name__ == "__main__":
    unittest.main()
