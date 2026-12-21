"""Small exact checks for the graded spacetime and source examples."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
import unittest


def bracket(i, j):
    # [e_i,e_j] on two independent oriented three-dimensional simple factors.
    if i == j or i//3 != j//3:
        return {}
    k = 3*(i//3) + 3-i%3-j%3
    return {k: 1 if (j-i) % 3 == 1 else -1}


def nabla(i, j):
    # Derive the connection by Koszul with -Killing = 2 I.
    out = {}
    for k in range(6):
        value = Q(bracket(i, j).get(k, 0) - bracket(j, k).get(i, 0)
                  + bracket(k, i).get(j, 0), 2)
        if value:
            out[k] = value
    return out


def curvature(i, j, k, l):
    return sum(nabla(j, k).get(b, 0)*nabla(i, b).get(l, 0)
               - nabla(i, k).get(b, 0)*nabla(j, b).get(l, 0)
               - bracket(i, j).get(b, 0)*nabla(b, k).get(l, 0)
               for b in range(6))


def wedge(left, right):
    if set(left).intersection(right):
        return 0, ()
    inversions = sum(i > j for i in left for j in right)
    return (-1)**inversions, tuple(sorted(left+right))


def clean(terms):
    return {label: c for label, c in terms.items() if c}


class QGravity(unittest.TestCase):
    def test_killing_and_einstein(self):
        dim = 6
        for j, k in product(range(dim), repeat=2):
            metric = -sum(bracket(j, a).get(b, 0)*bracket(k, b).get(a, 0)
                          for a, b in product(range(dim), repeat=2))
            self.assertEqual(metric, 2*int(j == k))
            ric = sum(curvature(i, j, k, i) for i in range(dim))
            self.assertEqual(ric, Q(metric, 4))
            self.assertEqual(ric-Q(dim, 8)*metric+Q(1, 2)*metric, 0)
        self.assertNotEqual(curvature(0, 1, 1, 0), 0)
        self.assertEqual(curvature(0, 3, 3, 0), 0)

    def test_symmetric_square_trace(self):
        # Coefficient of the same component g_ij in -A^T g - g A.
        for diag in ([4, -1, 2], [1, -2, 3, -2], [5, 3, -4, -7, 3]):
            n = len(diag)
            trace = sum(-diag[i]-diag[j] for i in range(n) for j in range(i, n))
            self.assertEqual(trace, -(n+1)*sum(diag))
        for i in range(6):
            self.assertEqual(sum(bracket(i, j).get(j, 0) for j in range(6)), 0)

    def test_stokes_obstruction(self):
        # [X,Y]=Y.  Q(Y* wedge Z*) = -X* wedge Y* wedge Z*.
        s, term = wedge((0, 1), (2,))
        self.assertEqual((-s, term), (-1, (0, 1, 2)))
        self.assertEqual(wedge((0,), (0, 1))[0], 0)

    def test_source_differential_and_bv_cross_term(self):
        # F = s x + t xi c1 + u xi c2 - eta1 c1 - eta2 c2.
        # Label monomials by (x-power, ordinary source names, odd names).
        f = [(1, "s", (), 1), (0, "t", (0, 1), 1), (0, "u", (0, 2), 1),
             (0, "", (3, 1), -1), (0, "", (4, 2), -1)]
        q_eta = {3: "st", 4: "su"}
        qf, half_bracket = Counter(), Counter()
        for x, a, odd, c in f:
            self.assertFalse(x and 0 in odd)  # Delta F = 0
            for pos, index in enumerate(odd):
                if index in q_eta:
                    qf[x, "".join(sorted(a+q_eta[index])),
                       odd[:pos]+odd[pos+1:]] += (-1)**pos*c
            # For even F with no c*, {F,F}/2 = Delta(F^2)/2.
            for y, b, other, d in f:
                if not (x+y and 0 in odd+other):
                    continue
                seq = odd+other
                pos = seq.index(0)
                sg, rest = wedge(seq[:pos], seq[pos+1:])
                half_bracket[x+y-1, "".join(sorted(a+b)), rest] += (
                    Q((x+y)*c*d*(-1)**pos*sg, 2))
        self.assertEqual(clean(half_bracket), {(0, "st", (1,)): 1,
                                               (0, "su", (2,)): 1})
        qf.update(half_bracket)
        self.assertEqual(clean(qf), {})


if __name__ == "__main__":
    unittest.main()
