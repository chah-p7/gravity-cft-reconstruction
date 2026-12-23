"""Finite checks for 4A. Rows index bra vectors, columns index kets."""
import unittest
from itertools import product
from fractions import Fraction as F


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    i = 0
    for j in range(len(a[0])):
        pivot = next((r for r in range(i, len(a)) if a[r][j]), None)
        if pivot is None:
            continue
        a[i], a[pivot] = a[pivot], a[i]
        scale = a[i][j]
        a[i] = [v/scale for v in a[i]]
        for r in range(len(a)):
            if r != i:
                a[r] = [v-a[r][j]*w for v, w in zip(a[r], a[i])]
        i += 1
    return i


class DerivedGNS(unittest.TestCase):
    def test_quartet_and_surviving_ghosts(self):
        deg = dict(O=0, u=-1, v=0, w=0, z=1, r=-1, s=1)
        d = {"u":"v", "w":"z"}
        g = {"OO":1, "uz":1, "zu":-1, "vw":1, "wv":1, "rs":1, "sr":-1}
        for x, y in product(deg, repeat=2):
            sign = (-1)**(deg[x]*deg[y] % 2)
            self.assertEqual(g.get(x+y, 0), sign*g.get(y+x, 0))
            self.assertEqual(g.get(d.get(x,"_")+y, 0)
                             + (-1)**(deg[x] % 2)*g.get(x+d.get(y,"_"), 0), 0)
        self.assertEqual(rank([[g.get(x+y, 0) for y in deg] for x in deg]), 7)
        self.assertEqual(set(deg)-set(d)-set(d.values()), {"O","r","s"})
        self.assertLess(g.get("ww",0)+g.get("vv",0)-g["wv"]-g["vw"], 0)

    def test_quasi_isomorphic_input_extra_state(self):
        # d(a,b)=(a-b)(e12+e21). Gram matrix is twice the normalized pairing.
        differential = [[1,-1],[1,-1]]
        gram = [[1,0,0,0],[0,1,0,0],[0,0,0,0],[0,0,0,0]]
        self.assertEqual(2-rank(differential), 1)
        self.assertEqual(rank(gram), 2)
        self.assertEqual(rank([[1,1],[1,-1]]), 2)  # image plus H^1 representative
        self.assertEqual(rank([[2,0],[0,0]]), 1)  # restriction to 1 and e12-e21

    def test_balanced_cut(self):
        # Basis f_i tensor v_j. Balance each matrix unit E_ab.
        for n in (2,3):
            cols = list(product(range(n), repeat=2))
            for algebra, dim in ((cols, 1), ([(a,a) for a in range(n)], n)):
                rows = []
                for (a,b),(i,j) in product(algebra,cols):
                    rows.append([int(i==a and (k,l)==(b,j)) -
                                 int(j==b and (k,l)==(i,a)) for k,l in cols])
                self.assertEqual(n*n-rank(rows), dim)

    def test_higher_tor(self):
        # k over k[e]/e^2. Before tensor, im(e)=ker(e); after tensor e acts by 0.
        m = [[0,0],[1,0]]
        self.assertEqual(rank(m), 1)
        self.assertEqual([[sum(m[i][k]*m[k][j] for k in range(2)) for j in range(2)]
                          for i in range(2)], [[0,0],[0,0]])
        self.assertEqual(1-2*rank([[0]]), 1)


if __name__ == "__main__":
    unittest.main()
