"""Formal source coefficients, using only identities in the BV complex."""

from fractions import Fraction as Q
from math import factorial
import unittest


def moment(n, mass, h):
    # Closed form from counting pairings, independent of a contour.
    if n % 2:
        return Q(0)
    k = n//2
    return Q(factorial(n), 2**k*factorial(k))*(h/mass)**k


def coeff(j, r, m, h):
    """[J^j g^r] of the base-normalized formal quartic state."""
    if j < 0 or r < 0:
        return Q(0)
    return ((-1)**r * moment(j+4*r, m, h) /
            (h**(j+r)*24**r*factorial(j)*factorial(r)))


class FormalBV(unittest.TestCase):
    def test_exact_insertions_have_zero_expectation(self):
        for h, m in [(Q(3, 7), Q(2)), (Q(1), Q(-2, 3))]:
            self.assertEqual(moment(1, m, h), 0)
            for n in range(1, 25):
                # D(x^n xi) = h n x^(n-1) - m x^(n+1).
                self.assertEqual(h*n*moment(n-1, m, h), m*moment(n+1, m, h))

    def test_generating_series(self):
        h, m = Q(3, 5), Q(4, 7)
        for k in range(9):
            self.assertEqual(coeff(2*k, 0, m, h),
                             1/((2*m*h)**k*factorial(k)))
        self.assertEqual(coeff(0, 1, m, h), -h/(8*m*m))
        self.assertEqual(coeff(0, 2, m, h), 35*h*h/(384*m**4))

    def test_source_equations(self):
        h, m = Q(7, 6), Q(11, 4)
        for j in range(11):
            for r in range(7):
                first = h*(j+1)*coeff(j+1, r, m, h)
                third = h**3*(j+3)*(j+2)*(j+1)*coeff(j+3, r-1, m, h)
                self.assertEqual(m*first+third/6, coeff(j-1, r, m, h))
                fourth = (
                    h**4*Q(factorial(j+4), factorial(j))*coeff(j+4, r, m, h))
                self.assertEqual(h*(r+1)*coeff(j, r+1, m, h), -fourth/24)

    def test_mixed_obstruction_mod_hbar(self):
        # Monomials x^a xi^b c^d with no c* factor. Delta = d_x d_xi.
        def delta(x):
            return {(a-1, 0, d): a*value
                    for (a, b, d), value in x.items() if b and a}
        x, xi_c = {(1, 0, 0): 1}, {(0, 1, 1): 1}
        self.assertEqual(delta(x), {})
        self.assertEqual(delta(xi_c), {})
        # Thus the entire bracket is the cross term of Delta.
        bracket = delta({(1, 1, 1): 1})
        self.assertEqual(bracket, {(0, 0, 1): 1})
        # Every hbar Delta boundary reduces to zero in the same quotient.
        self.assertNotEqual(bracket, {})


if __name__ == "__main__":
    unittest.main()
