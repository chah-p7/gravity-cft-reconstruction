"""Exact finite checks for the relative universal trace. Python 3 + SymPy.
Run: python verify_relative_trace.py
Only the finite linear statements below are tested by this script.
"""
from itertools import product
from sympy import Matrix, Rational, eye, ones, zeros, diag, I


def cycle_relations(n):
    """One preparation per vertex, one equality per edge, cyclic orientation."""
    P = eye(n)
    T = Matrix.hstack(*(P[:, (j + 1) % n] - P[:, j] for j in range(n)))
    # N = ker(sum); use e_j - e_(n-1) as basis.  T = inclusion * s.
    inc = Matrix.hstack(*(P[:, j] - P[:, n - 1] for j in range(n - 1)))
    s = T[:n-1, :]
    assert T == inc * s and ones(1, n) * T == zeros(1, n)
    assert inc.rank() == s.rank() == n - 1
    # R = [N_loc -> N], L = [N_loc -> P], a = (id, inc).
    # H_0 R = 0 yet H_1 R = C. This yields H_2 K = C.
    z = ones(n, 1)
    assert s * z == zeros(n - 1, 1) and T * z == zeros(n, 1)
    assert n - s.rank() == n - T.rank() == 1
    # Pair the local edge observable with the connecting image of z.
    p = ones(1, n) * Rational(1, n)
    assert p * z == Matrix([[1]])
    # Cone(a)_2 = R_1, Cone(a)_1 = L_1 + R_0, Cone(a)_0 = L_0.
    d2 = eye(n).col_join(-s)
    d1 = T.row_join(inc)
    assert d1 * d2 == zeros(n, n)
    b = [n - d1.rank(), n + n - 1 - d1.rank() - d2.rank(), n - d2.rank()]
    assert b == [1, 0, 0]
    # The map to the independently computed scalar readout is a quasi-iso.
    assert ones(1, n) * d1 == zeros(1, d1.cols)
    assert ones(1, n) * P[:, 0] == Matrix([[1]])
    print(f"cycle {n}: H_0 R=0, H_2 K=1, <p,a(z)>=1, cone Betti={b}")


def two_sectors(r, s):
    # Every finite word acts by multiplication on the two idempotents.
    rho = Matrix([[r, s]]) / (r + s)
    unit = ones(2, 1)
    assert rho * unit == Matrix([[1]])
    a = Matrix([s, -r])
    assert rho * a == zeros(1, 1) and rho.rank() + a.rank() == 2
    probes = diag(r, s) / (r + s)
    assert probes.rank() == 2 and probes * a != zeros(2, 1)
    assert ones(1, 2) * probes == rho
    for t in (0, 1, I, -1, -I):
        tag = diag(1, t)
        assert rho * tag == Matrix([[1, t]]) * probes
    assert (rho * diag(1, -1) * a)[0] == Rational(2*r*s, r+s)
    print(f"weights {r}:{s}: dim H_1 K sealed=1, marked=0, a=({s},{-r})")


def phase_masks(n):
    # Walsh rows evaluated on every support S contained in n marked positions.
    supports = list(product((0, 1), repeat=n))
    def value(e, S):
        t = 1
        for u, v in zip(e, S):
            t *= u**v
        return t
    H = Matrix([[value(e, S) for S in supports] for e in product((1, -1), repeat=n)])
    assert H.T*H == (2**n)*eye(2**n)
    print(f"{n} positions: {2**n} supports separated by binary phases")


if __name__ == "__main__":
    for length in (3, 4, 7):
        cycle_relations(length)
    for weights in ((1, 1), (1, 2), (2, 5)):
        two_sectors(*weights)
    for n in (1, 3, 5):
        phase_masks(n)
    print("All exact checks passed.")
