"""Integral and real checks for two Einstein mapping tori. Requires SymPy."""
from itertools import product
import sympy as s
from sympy.matrices.normalforms import smith_normal_form

def check(A, wanted):
    assert A.det() == 1 and A**2 == s.eye(3)
    B = s.diag(A, 1)
    mats = []
    for i in range(4):
        for j in range(i,4):
            E = s.zeros(4)
            E[i,j] = E[j,i] = 1
            mats.append((B.T*E*B-E).reshape(16,1))
    assert 10-s.Matrix.hstack(*mats).rank() == 6
    assert 4-(B-s.eye(4)).rank() == 2
    D = smith_normal_form(A-s.eye(3), domain=s.ZZ)
    ds = [abs(int(D[i,i])) for i in range(3)]
    assert ds == wanted
    for n in range(2, 11):
        count = sum(all(a % n == 0 for a in (A.T-s.eye(3))*s.Matrix(x))
                    for x in product(range(n), repeat=3))
        assert count == s.prod(s.gcd(n, d) for d in ds)
        if n == 2:
            print("Smith:", ds, "marked trace:", count, "characters:", n*count)

if __name__ == "__main__":
    check(s.diag(-1,-1,1), [2,2,0])
    check(s.Matrix([[0,1,0],[1,0,0],[0,0,-1]]), [1,2,0])
