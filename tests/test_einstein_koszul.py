"""Finite polynomial checks for Einstein_Scale_Cohomology_zh.md, §§2–3.

A key is (powers of y, exterior mask). Slots 0..N-1 are the original dt_i,
followed by two horizontal slots. All coefficients are exact rationals.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
import unittest


def add(*forms):
    result = {}
    for form in forms:
        for key, value in form.items():
            result[key] = result.get(key, 0) + value
    return {key: v for key, v in result.items() if v}


def scaled(form, factor):
    return {key: factor*v for key, v in form.items() if factor*v}


def vertical_degree(powers, mask):
    return (mask & ((1 << len(powers))-1)).bit_count()


def operate(form, *, contract=False, mixed=False):
    """b (contract), delta_0, or delta_0 + (y_0 + y_1) dz wedge (mixed)."""
    result = {}
    for (powers, mask), value in form.items():
        n = len(powers)
        for i in range(n):
            slots = (i, n) if mixed and i < 2 else (i,)
            for slot in slots:
                bit = 1 << slot
                if bool(mask & bit) != contract or (contract and not powers[i]):
                    continue
                sign = (-1)**((mask & (bit-1)).bit_count())
                new = list(powers)
                new[i] += -1 if contract else 1
                key = (tuple(new), mask ^ bit)
                coeff = sign * value * (powers[i] if contract else 1)
                result[key] = result.get(key, 0) + coeff
    return {key: v for key, v in result.items() if v}


def primitive(form):
    # b J_v on monomials. For the auxiliary top-degree check only, project
    # away the constant vertical top form instead of dividing by zero.
    integral = {}
    for (powers, mask), value in form.items():
        weight = sum(powers) + len(powers) - vertical_degree(powers, mask)
        if weight:
            integral[powers, mask] = Fraction(value, weight)
    return operate(integral, contract=True)


class EinsteinKoszul(unittest.TestCase):
    def test_anticommutator_and_top_exception(self):
        total = exceptions = 0
        for n in range(1, 7):
            for degree in range(4):
                for indices in combinations_with_replacement(range(n), degree):
                    powers = tuple(indices.count(j) for j in range(n))
                    for mask in range(1 << (n+2)):
                        form = {(powers, mask): 1}
                        delta = operate(form)
                        v = vertical_degree(powers, mask)
                        lhs = add(operate(delta, contract=True),
                                  operate(operate(form, contract=True)))
                        self.assertEqual(lhs, scaled(form, degree+n-v))
                        restored = add(primitive(delta), operate(primitive(form)))
                        top = degree == 0 and v == n
                        self.assertEqual(restored, {} if top else form)
                        exceptions += int(top)
                        total += 1
        self.assertEqual((total, exceptions), (31744, 24))

    def test_descent_with_mixed_horizontal_part(self):
        # S = ((t_0+z)^2 + (t_1+z)^2 + t_2^2)/2, y_i = dS/dt_i.
        # Keeping dt fixed entails eta=(y_0+y_1)dz. Here q=2 and N=3.
        seed = {((0, 1, 0), 1 << 2): 1, ((0, 0, 1), 1 << 4): -2}
        closed = operate(seed, mixed=True)
        self.assertFalse(operate(closed, mixed=True))
        residual = closed
        preimage = {}
        for v in (2, 1):
            highest = {key: c for key, c in residual.items() if vertical_degree(*key) == v}
            self.assertTrue(highest)
            self.assertFalse(operate(highest))
            step = primitive(highest)
            preimage = add(preimage, step)
            residual = add(residual, scaled(operate(step, mixed=True), -1))
            self.assertTrue(all(vertical_degree(*key) < v for key in residual))
        self.assertFalse(residual)
        self.assertEqual(operate(preimage, mixed=True), closed)
        self.assertNotEqual(operate(preimage), closed)


if __name__ == '__main__':
    unittest.main()
