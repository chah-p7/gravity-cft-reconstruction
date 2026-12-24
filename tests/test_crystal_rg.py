"""Exact polynomial checks for QUANTUM_THEORY_zh.md. Standard library only."""
from fractions import Fraction as F
from math import comb, exp, factorial, log
import unittest


def moment(n, v):
    if n % 2:
        return 0
    r = n // 2
    return factorial(n) // (2**r * factorial(r)) * v**r


def heat(poly, v):
    """Sum coefficients of E[(x+y)^n] for Var(y)=v, lowest degree first."""
    out = [0] * len(poly)
    for n, c in enumerate(poly):
        for i in range(n + 1):
            out[i] += c * comb(n, i) * moment(n-i, v)
    return out


def hermite_four(v):
    return [3*v*v, 0, -6*v, 0, 1]


def homotopy(n, a, hbar):
    # The returned dict represents sum c_j y^j eta.
    if n <= 0:
        return {}
    return {n-1: -1/a, **{j: c*hbar*(n-1)/a
                           for j,c in homotopy(n-2,a,hbar).items()}}


def differential(poly, a, hbar, size):
    out = [0]*size
    for j,c in poly.items():
        if j:
            out[j-1] += c*hbar*j
        out[j+1] -= a*c
    return out


class RelativeTrace(unittest.TestCase):
    def test_scale_composition(self):
        v,w = F(2,7),F(5,9)
        for n in range(16):
            f = [0]*n + [1]
            self.assertEqual(heat(heat(f,v),w),heat(f,v+w))
            self.assertEqual(heat(heat(f,v),-v),f)

    def test_wick_sign(self):
        for v in (F(1),F(2,5),F(7,2)):
            self.assertEqual(heat(hermite_four(v), v), [0,0,0,0,1])
            self.assertEqual(heat([0]*4+[1],v), [3*v*v,0,6*v,0,1])

    def test_bv_retraction(self):
        a,hbar = F(7,4),F(3,5)
        for n in range(14):
            even = [0]*n+[1]
            even[0] -= moment(n,hbar/a)
            self.assertEqual(differential(homotopy(n,a,hbar),a,hbar,n+1),even)
            dh = differential({n:1},a,hbar,n+2)
            self.assertEqual(heat(dh,hbar/a)[0],0)
            hd = [0]*(n+1)
            for i, coefficient in enumerate(dh):
                for j, value in homotopy(i,a,hbar).items():
                    hd[j] += coefficient*value
            self.assertEqual(hd,[0]*n+[1])

    def test_shared_boundary(self):
        # Conditional product versus Wick pairings grouped by cross-edge count.
        for m in range(9):
            for n in range(9):
                a,b = heat([0]*m+[1],1),heat([0]*n+[1],1)
                sewn = sum(x*y*moment(i+j,1) for i,x in enumerate(a)
                           for j,y in enumerate(b))
                joint = sum(comb(m,k)*comb(n,k)*factorial(k)
                            * moment(m-k,2)*moment(n-k,2)
                            for k in range(min(m,n)+1))
                self.assertEqual(sewn,joint)
                if (m,n)==(4,4):
                    self.assertEqual(sewn,456)
                    self.assertEqual(sewn-moment(m,2)*moment(n,2),312)

    def test_wilson_bound(self):
        for kappa,rate in [(0,0),(1,0),(0,log(2)/2),(0.4,0.7)]:
            # SU(2) heat times independent jumps by the central element -1.
            m1 = 2*exp(-0.75*kappa-2*rate)
            m2 = 1+3*exp(-2*kappa)
            gap = m2-1-3*(m1/2)**(8/3)
            if rate:
                self.assertGreater(gap,0)
            else:
                self.assertAlmostEqual(gap,0)
            if not kappa and rate:
                self.assertAlmostEqual(m1,1)
                self.assertAlmostEqual(m2,4)


if __name__ == "__main__":
    unittest.main()
