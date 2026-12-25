"""Numerical checks of the analytic cusp formulas, not the full spectrum.
Requires SciPy. Run python research/check_york_torus.py.
"""
from math import pi, sqrt, exp, sinh, asinh, log, sin, cos
from scipy.integrate import quad
from scipy.special import k1
import unittest


def radial(t, u):
    # r = 2 asinh(u/2), s = r + v^2 removes the square-root endpoint.
    r = 2*asinh(u/2)
    def f(v):
        s = r + v*v
        if s*s/(4*t) > 650:
            return 0.
        return 2*v*s*exp(-s*s/(4*t))/sqrt(2*sinh((s+r)/2)*sinh(v*v/2))
    return sqrt(2)*exp(-t/4)/(4*pi*t)**1.5 * quad(f,0,6,epsabs=2e-12)[0]


class YorkChecks(unittest.TestCase):
    def test_abel_integral(self):
        for t in (0.03,0.1,0.3):
            val = quad(lambda u: radial(t,u),0,60,epsabs=2e-10)[0]
            self.assertAlmostEqual(val, exp(-t/4)/(4*sqrt(pi*t)), delta=2e-9)

    def test_parabolic(self):
        for k in range(1,6):
            a = k/6
            val = sum(cos(2*pi*a*n)/n for n in range(1,60001))
            self.assertLess(abs(val+log(2*sin(pi*a))), 2e-5)

    def test_subordination(self):
        for beta in (0.05,0.2,1,4):
            # t = beta^2/(4u) resolves the narrow peak at small beta.
            val = quad(lambda u: exp(-u-beta**2/(16*u)), 0, float("inf"),
                       epsabs=2e-12, epsrel=2e-12)[0]/(pi*beta)
            self.assertAlmostEqual(val, k1(beta/2)/(2*pi),delta=1e-8)

    def test_tail(self):
        # Cut at y=1. Compare both orders of integration for translations.
        t = 0.12
        for n in (1,2,3):
            val = quad(lambda y: radial(t,n/y)/y**2,1,100,epsabs=1e-9)[0]
            ref = quad(lambda u: radial(t,u),n/100,n,epsabs=1e-9)[0]/n
            self.assertAlmostEqual(val, ref, delta=1e-8)


if __name__ == '__main__':
    for k in (1,2,3):
        print('k, lower bound, 1/beta coefficient:',
              k, 2*pi*(k/6)*sqrt(3/8), -log(2*sin(pi*k/6))/pi)
    unittest.main()
