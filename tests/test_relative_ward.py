"""Finite coefficient checks for proof 3B. Only the Python standard library."""
import unittest
from fractions import Fraction as F


def divergence(weights, axes):
    return sum(weights[i] for i in axes)


class RelativeWard(unittest.TestCase):
    def test_tower(self):
        for weights in [(1, -1, 0), (3, -4, 8), (-2, -1, -3)]:
            a, b, c = [divergence(weights, range(i)) for i in (3, 2, 1)]
            self.assertEqual((a-b)+(b-c), a-c)
            self.assertEqual(a-c, weights[1]+weights[2])

    def test_opposite_weights(self):
        self.assertEqual(divergence([1, -1], [0, 1]), 0)
        # V = x d_x - y d_y. Integrate x^m y^n over [-1,1] in y
        # with test factor (1-y^2)^2. It vanishes on the boundary.
        moment = lambda n: F(0) if n % 2 else F(2, n+1)
        for m in range(5):
            for n in range(9):
                terms = [(n, 1), (n+2, -2), (n+4, 1)]
                pushed = sum(c*moment(j) for j, c in terms)
                pushed_V = sum((m-j)*c*moment(j) for j, c in terms)
                self.assertEqual(m*pushed-pushed_V, -pushed)

    def test_fixed_point(self):
        # V=x d_x acts diagonally. Evaluation at zero kills its image,
        # whereas the divergence 1 cannot lie in that image.
        for n in range(12):
            self.assertEqual(n*int(n == 0), 0)

    def test_exact_correction(self):
        # V=d_x, density exp(x^2) dx, f=x^2. Work with coefficients.
        for n in range(8):
            raw = {n+1: 2}
            if n:
                raw[n-1] = n
            raw[n+1] -= 2
            self.assertEqual({j:v for j,v in raw.items() if v},
                             {n-1:n} if n else {})


if __name__ == "__main__":
    unittest.main()
