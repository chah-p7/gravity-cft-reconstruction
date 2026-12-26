"""Exact scalar checks for Einstein_Scale_zh.md (SymPy).

The transverse differential and cutoff corrections have separate, standard-
library tests: python -m unittest discover -s tests -p 'test_einstein_*.py'.
"""
from functools import lru_cache

import sympy as s

u, r, b = s.symbols('u r b', positive=True)
y, h = s.symbols('y h')


def equal(left, right, label):
    # Do not turn a run under python -O into an unconditional success.
    error = s.simplify(left - right)
    if error != 0:
        raise AssertionError(f'{label}: difference {error}')


def jacobian(j):
    """Coefficient of h**j in P(ds/dy) by Lagrange reversion."""
    degree = s.Rational(2*j + 1, 2)
    return ((-1)**j * s.factorial2(2*j - 1) * s.binomial(-degree, 2*j)
            / ((6*b*r)**degree * (3*r)**(2*j)))


def check_coordinate():
    A = -3*b*r**2
    phase = A*u + b*u**3
    w = (u-r)*s.sqrt(2*b*(u+2*r))
    slope = s.diff(w, u)
    equal(phase + 2*b*r**3, w**2/2, 'normal form')
    equal(slope, 3*b*(u+r)/s.sqrt(2*b*(u+2*r)), 'signed derivative')
    equal(slope.subs(u, r), s.sqrt(6*b*r), 'orientation at the saddle')
    equal(w.subs(u, 0), -2*s.sqrt(b)*r**s.Rational(3, 2), 'open endpoint')
    equal(s.diff(phase.subs(u, r), r)/s.diff(A, r), r, 'dS*/dA')

    # Cross-check reversion against repeated d/dy = (1/w') d/du.
    inv = s.factor(1/slope)
    for j in range(3):
        if j:
            for _ in range(2):
                inv = s.factor(s.diff(inv, u)/slope)
        direct = (-1)**j * inv.subs(u, r) / (2**j * s.factorial(j))
        equal(jacobian(j), direct, f'direct Jacobian at order {j}')

    def dA(f):
        return s.diff(f, r)/s.diff(A, r)

    # h Z'' + 2r Z' + r' Z = 0, derivatives taken at fixed b.
    previous = s.Integer(0)
    for j in range(13):
        z = jacobian(j)
        equal(dA(dA(previous)) + 2*r*dA(z) + dA(r)*z, 0, f'transport {j}')
        previous = z


def proj(n):
    return s.Integer(0) if n % 2 else (-h)**(n//2)*s.factorial2(n-1)


@lru_cache(None)
def hom(n):
    if n == 0:
        return s.Integer(0)
    if n == 1:
        return s.Integer(1)
    return y**(n-1) - h*(n-1)*hom(n-2)


def check_vertical():
    for n in range(41):
        f = hom(n)
        equal(s.expand(h*f.diff(y) + y*f - y**n + proj(n)), 0, f'LH {n}')
        equal(s.expand(hom(n+1) + (h*n*hom(n-1) if n else 0)), y**n, f'HL {n}')
        equal(s.expand(proj(n+1) + (h*n*proj(n-1) if n else 0)), 0, f'PL {n}')

    # Invert f + h d/du away from the saddle, tracking the exact remainder.
    f = 1 + u
    term = v = 1/f
    for j in range(1, 7):
        term = s.factor(-term.diff(u)/f)
        v += h**j * term
    equal(f*v + h*v.diff(u), 1 + h**7*term.diff(u), 'noncritical inverse')


def critical_value(a, b):
    """Minimum at an interior, nondegenerate stationary point only."""
    if b <= 0 or a >= 0:
        raise ValueError('requires b > 0 and a < 0')
    return s.simplify(-2*b*(-s.sympify(a)/(3*b))**s.Rational(3, 2))


def check_matching():
    for a, coeff in ((0, 1), (1, 1), (0, 0), (-3, 0)):
        try:
            critical_value(a, coeff)
        except ValueError:
            continue
        raise AssertionError(f'invalid saddle accepted: {a}, {coeff}')
    equal(critical_value(-3, 1) + critical_value(-12, 1), -18, 'separate')
    equal(critical_value(-15, 2), -5*s.sqrt(10), 'shared')
    equal(critical_value(-3, 1) + critical_value(-6, 2),
          critical_value(-9, 3), 'same radius')


def check_conformal_hessian():
    # Integrated density after integration by parts, u = t*f + w*g.
    t, w, f, g, ff, fg, gg, ell = s.symbols('t w f g ff fg gg ell')
    phi = t*f + w*g
    gradient_sq = t**2*ff + 2*t*w*fg + w**2*gg
    density = (s.exp(phi)*(-6/ell**2 + 2*gradient_sq)
               + 2*s.exp(3*phi)/ell**2)
    origin = {t: 0, w: 0}
    equal(density.diff(t).subs(origin), 0, 'first conformal variation')
    equal(density.diff(t, w).subs(origin), 4*fg + 12*f*g/ell**2, 'Hessian')


if __name__ == '__main__':
    check_coordinate()
    check_vertical()
    check_matching()
    check_conformal_hessian()
    print('Signed coordinate, Jacobian (direct j=0..2, transport j=0..12),')
    print('41 monomials, noncritical inverse, matching and conformal Hessian passed.')
