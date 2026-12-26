"""Finite checks for the shifted maps and overlap in Einstein_Scale_zh.md.

Sparse polynomials in h, y, t (t=r, B=1) modulo h**7. Negative y powers
are allowed only on the punctured chart; P always sees regular input.
Forms are ordered as 1, dt, dy, dy^dt. The target has slots 1, dt.
"""
from math import prod
import unittest

ORDER = 6
ONE = {(0, 0, 0): 1}
ZERO = {}


def add(*polys):
    result = {}
    for poly in polys:
        for key, coeff in poly.items():
            result[key] = result.get(key, 0) + coeff
    return {key: v for key, v in result.items() if v}


def shift(poly, factor=1, h=0, y=0, t=0):
    return {(i+h, j+y, k+t): factor*v for (i, j, k), v in poly.items()
            if i+h <= ORDER and factor*v}


def mul(a, b):
    return add(*(shift(a, v, *key) for key, v in b.items()))


def hdy(f):
    return {(i+1, j-1, k): j*v for (i, j, k), v in f.items() if j and i < ORDER}


def L(f):
    return add(shift(f, y=1), hdy(f))


def Dt(f):
    # h d/dt + dS*/dt, with S* = -2t^3.
    return add(shift(f, -6, t=2),
               {(i+1, j, k-1): k*v for (i, j, k), v in f.items() if k and i < ORDER})


def P(f):
    if any(j < 0 for _, j, _ in f):
        raise ValueError('P requires regular coefficients at y=0')
    return add(*({(i+j//2, 0, k): (-1)**(j//2)*prod(range(1, j, 2))*v}
                 for (i, j, k), v in f.items() if j % 2 == 0 and i+j//2 <= ORDER))


def primitive(f, *, punctured):
    # H starts with Q (subtract the constant before division); K with 1/y.
    result = ZERO
    for _ in range(ORDER+1):
        if not punctured:
            f = {key: v for key, v in f.items() if key[1] != 0}
        term = shift(f, y=-1)
        result = add(result, term)
        f = shift(hdy(term), -1)
    return result


def sum_forms(*forms):
    return tuple(add(*slot) for slot in zip(*forms))


def scale(f, form):
    return tuple(mul(f, slot) for slot in form)


def minus(form):
    return tuple(shift(slot, -1) for slot in form)


def D(v):
    a, b, c, _ = v
    return ZERO, Dt(a), L(a), add(L(b), shift(Dt(c), -1))


def target_d(w):
    return ZERO, shift(Dt(w[0]), -1)


def project(v):
    return P(v[2]), P(v[3])


def include(w):
    return ZERO, ZERO, *w


def h(v):
    return primitive(v[2], punctured=False), primitive(v[3], punctured=False), ZERO, ZERO


def k(v):
    return primitive(v[2], punctured=True), primitive(v[3], punctured=True), ZERO, ZERO


# A nonconstant cutoff jet on the transition band only. In particular, do
# not apply P to this jet as if it specified the plateau at the saddle.
CHI = {(0, 2, 1): 1, (0, 1, 2): 1, (0, 0, 0): 2}
COMPLEMENT = add(ONE, shift(CHI, -1))


def i0(w):
    return scale(CHI, include(w))


def chain_error(inclusion, w):
    return sum_forms(D(inclusion(w)), minus(inclusion(target_d(w))))


def corrected_i(w):
    return sum_forms(i0(w), minus(k(chain_error(i0, w))))


def h0(v):
    return sum_forms(scale(CHI, h(v)), scale(COMPLEMENT, k(v)))


def R(v):
    return sum_forms(v, minus(corrected_i(project(v))), minus(D(h0(v))), minus(h0(D(v))))


def corrected_h(v):
    return sum_forms(h0(v), k(R(v)))


def sample(n):
    return {(0, n, 1): 1, (1, n+1, 3): -3, (2, n+2, 2): 7}


def forms():
    for n in range(12):
        for slot in range(4):
            yield tuple(sample(n) if j == slot else ZERO for j in range(4))


class EinsteinScale(unittest.TestCase):
    def test_regular_and_punctured_primitives(self):
        for n in range(112):
            f = sample(n)
            self.assertEqual(P(L(f)), ZERO)
            self.assertEqual(primitive(L(f), punctured=False), f)
            self.assertEqual(L(primitive(f, punctured=False)), add(f, shift(P(f), -1)))
            self.assertEqual(primitive(L(f), punctured=True), f)
            self.assertEqual(L(primitive(f, punctured=True)), f)
        with self.assertRaises(ValueError):
            P(primitive(ONE, punctured=True))

    def test_shift_and_local_homotopies(self):
        for v in forms():
            w = project(v)
            self.assertFalse(any(D(D(v))))
            self.assertEqual(project(D(v)), target_d(w))
            self.assertEqual(project(include(w)), w)
            self.assertFalse(any(chain_error(include, w)))
            self.assertEqual(sum_forms(D(h(v)), h(D(v)), include(w)), v)
            self.assertEqual(sum_forms(D(k(v)), k(D(v))), v)

    def test_transition_with_transverse_direction(self):
        for v in forms():
            w = project(v)
            self.assertFalse(any(chain_error(corrected_i, w)))
            self.assertEqual(D(R(v)), R(D(v)))
            self.assertEqual(sum_forms(D(corrected_h(v)), corrected_h(D(v)), corrected_i(w)), v)

    def test_incorrect_maps_have_witnesses(self):
        # Failure of each tempting shortcut, not just success of the final map.
        self.assertTrue(any(chain_error(i0, (ONE, ZERO))))
        self.assertTrue(any(any(R(v)) for v in forms()))  # omitting kR
        self.assertTrue(any(project(D(v)) != minus(target_d(project(v))) for v in forms()))

    def test_relative_class_and_exact_perturbations(self):
        # The real cutoff is identically one near the saddle; a jet through
        # order 2*ORDER suffices for P modulo h**(ORDER+1).
        plateau = add(ONE, shift(ONE, y=2*ORDER+2, t=1))
        amplitude = add(ONE, shift(ONE, h=1, t=3))
        representative = mul(plateau, amplitude)
        self.assertEqual(P(representative), amplitude)
        for n in range(12):
            f = sample(n)
            self.assertEqual(P(add(representative, L(f))), amplitude)
            # On the overlap, the vertical differential is just L, and i'=i0.
            residual = add(f, shift(mul(CHI, P(f)), -1))
            naive = add(mul(CHI, primitive(f, punctured=False)),
                        mul(COMPLEMENT, primitive(f, punctured=True)))
            error = add(residual, shift(L(naive), -1))
            self.assertEqual(L(add(naive, primitive(error, punctured=True))), residual)


if __name__ == '__main__':
    unittest.main()
