"""Finite checks for 1A and 3C. Use only the Python standard library."""
import itertools
import unittest
from fractions import Fraction as Q


def moment(n):
    """Standard Gaussian moment. Negative indices occur only with zero coefficient."""
    if n < 0 or n % 2:
        return 0
    value = 1
    for k in range(1, n, 2):
        value *= k
    return value


def score(a):
    # X=x^a d/dx, J_X=x^(a+1)-a x^(a-1)
    return {n: c for n, c in ((a+1, 1), (a-1, -a)) if c}


def apply(a, poly):
    return {a+n-1: n*c for n, c in poly.items() if n*c}


def scaled_difference(p, q):
    return {n: p.get(n, 0) - q.get(n, 0) for n in p.keys() | q.keys()
            if p.get(n, 0) != q.get(n, 0)}


def submasks(mask):
    return (i for i in range(mask+1) if i & mask == i)


class ExperimentalAction(unittest.TestCase):
    def test_integration_by_parts_and_bracket(self):
        for a in range(6):
            for n in range(10):
                self.assertEqual(n*moment(a+n-1),
                                 sum(c*moment(n+i) for i,c in score(a).items()))
            for b in range(6):
                lhs = scaled_difference(apply(a, score(b)), apply(b, score(a)))
                rhs = {n: (b-a)*v for n,v in score(a+b-1).items()} if a != b else {}
                self.assertEqual(lhs, rhs)

    def test_interior_gaussian_contraction(self):
        # Normalized hbar=1. Hermite basis v_n, with optional one exterior generator.
        # d(v_n e)=v_(n+1), H(v_n)=v_(n-1) e for n>=1.
        for n, q in itertools.product(range(12), range(2)):
            v = (n, q)
            def d(v):
                return (v[0]+1, 0) if v and v[1] else None
            def h(v):
                return (v[0]-1, 1) if v and not v[1] and v[0] else None
            self.assertIsNone(d(d(v)))
            images = [x for x in (d(h(v)), h(d(v))) if x is not None]
            self.assertEqual(images, [] if n+q == 0 else [v])

    def test_clique_recovery_and_failed_sewing(self):
        # Three binary sites on a path. Recover potentials from the weights only.
        for bad in (0, 1):
            weights = {}
            for mask in range(8):
                x, y, z = ((mask >> i) & 1 for i in range(3))
                weights[mask] = Q(2)**(x+2*y+z+x*y+3*y*z+bad*x*z)
            for middle in (0, 2):
                det = (weights[middle]*weights[middle|5]
                       - weights[middle|1]*weights[middle|4])
                self.assertEqual(det == 0, not bad)
            factors = {}
            for mask in range(8):
                potential = Q(1)
                for sub in submasks(mask):
                    potential *= weights[sub]**((-1)**bin(mask ^ sub).count("1"))
                factors[mask] = potential
                reconstructed = Q(1)
                for sub in submasks(mask):
                    reconstructed *= factors[sub]
                self.assertEqual(reconstructed, weights[mask])
            self.assertEqual(factors[5], 2**bad)
            self.assertEqual(factors[7], 1)

    def test_flat_inequivariant_line(self):
        # Equivariant sections over a point are fixed vectors of the stabilizer.
        for copies in range(1, 5):
            character = (-1)**copies
            self.assertEqual(character**2, 1)
            self.assertEqual((1+character)//2, int(copies % 2 == 0))


if __name__ == "__main__":
    unittest.main()
