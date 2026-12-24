"""Numerical and finite checks for Quantum_Crystal_Geometric_Trace_zh.md."""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import permutations, product
import unittest


def heat():
    with localcontext() as ctx:
        ctx.prec = 55
        w = [Decimal(2) ** (-n * (n + 2)) for n in range(9)]
        return (sum(w[:-1]), sum((n+1)**2 * x for n, x in enumerate(w[:-1])),
                2 * sum((x*y).sqrt() for x, y in zip(w, w[1:])))


class Crystal(unittest.TestCase):
    def test_marks(self):
        count = Counter(sum(a != b for a, b in zip(p, p[1:] + p[:1]))
                        for p in product(range(2), repeat=4))
        self.assertEqual(count, {0: 2, 2: 12, 4: 2})
        for q in (Fraction(1, 2), 1, -1):
            z = sum(v*q**k for k, v in count.items())
            self.assertEqual(z, (1+q)**4 + (1-q)**4)
            if q == Fraction(1, 2):
                self.assertEqual(z, Fraction(41, 8))
                self.assertEqual(1-2/z, Fraction(25, 41))

    def test_s3(self):
        group = list(permutations(range(3)))
        def mul(g, h):
            return tuple(g[i] for i in h)
        def sign(g):
            return (-1)**sum(g[j] > g[i] for i in range(3) for j in range(i))
        pairs = [(g,h) for g in group for h in group if mul(g,h) == mul(h,g)]
        self.assertEqual(sorted(Counter(g for g,h in pairs).values()), [2,2,2,3,3,6])
        self.assertEqual(Fraction(len(pairs), len(group)), 3)
        self.assertEqual(Fraction(sum(sign(g) for g,h in pairs), len(pairs)), Fraction(1,3))

    def test_b2(self):
        # Minimal CW structures have zero cellular differentials here.
        for ranks, expected in [((1,0,0), 2), ((1,1,0), 1),
                                ((1,0,1), 4), ((1,2,1), 1)]:
            h0,h1,h2 = [len(list(product(range(2), repeat=r))) for r in ranks]
            self.assertEqual(Fraction(h2*h0, h1), expected)

    def test_koszul(self):
        for a, expected in [(0,(1,1)), (1,(0,0)), (-2,(0,0))]:
            rank = int(a != 0)  # multiplication by a on a one-dimensional field
            self.assertEqual((1-rank, 1-rank), expected)

    def test_heat(self):
        with localcontext() as ctx:
            ctx.prec = 55
            half = [Decimal(2)**(-n*(n+2)) for n in range(9)]
            half = [x.sqrt() for x in half]
            torus, sphere, double = heat()
            self.assertLess(abs(sum(x*x for x in half[:8])-torus), Decimal('1e-50'))
            self.assertLess(abs(sum(((n+1)*x)**2 for n,x in enumerate(half[:8]))-sphere),
                            Decimal('1e-50'))
            wk = [[v if abs(i-j)==1 else Decimal(0) for j,v in enumerate(half)]
                  for i in range(9)]
            self.assertEqual(sum(wk[i][i] for i in range(9)), 0)
            closed = sum(wk[i][j]*wk[j][i] for i,j in product(range(9),repeat=2))
            self.assertLess(abs(closed-double), Decimal('1e-50'))
            self.assertLess(162*Decimal(2)**-80, Decimal('1.4e-22'))


if __name__ == '__main__':
    print('Torus, sphere, two Wilson loops:', *(format(x,'.15f') for x in heat()))
    unittest.main()
