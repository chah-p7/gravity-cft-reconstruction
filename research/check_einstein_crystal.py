"""Finite checks of the Einstein symbol and twisted residue formulas. Needs SymPy."""
import sympy as s
from itertools import combinations_with_replacement

indices = list(combinations_with_replacement(range(4), 2))
def flatten(H):
    return s.Matrix([H[i,j] for i,j in indices])

def symbol(k):
    k = s.Matrix(k)
    basis = s.eye(4)
    K = s.Matrix.hstack(*(flatten(k*u.T + u*k.T) for u in basis.columnspace()))
    def P(H):
        R = k.dot(k)*H + H.trace()*k*k.T - k*k.T*H - H*k*k.T
        return flatten(R - s.eye(4)*R.trace()/2)
    hs = []
    for i,j in indices:
        h = s.zeros(4)
        h[i,j] = h[j,i] = 1
        hs.append(h)
    B = s.Matrix.hstack(*(P(h) for h in hs))
    J = s.Matrix.hstack(*(h*k for h in hs))
    assert (B*K).is_zero_matrix and (J*B).is_zero_matrix
    assert (K.rank(), B.rank(), J.rank()) == ((4,6,4) if k.dot(k) else (0,0,0))

for k in [(0,0,0,0), (1,0,0,0), (1,2,-3,4), (0,2,0,-5)]:
    symbol(k)

a,b,h = s.symbols('a b h', nonzero=True)
def residue(n):
    r = -1-n
    return sum((a/h)**(r-2*j)*(-b/(2*h))**j/(s.factorial(r-2*j)*s.factorial(j))
               for j in range(r//2+1))

for n in range(-15, 10):
    assert s.simplify(h*n*residue(n-1)+a*residue(n)-b*residue(n+1)) == 0
assert residue(0) == 0 and residue(-1) == 1
print('OK: 4 Fourier symbols, 25 exact residue identities and 2 basis values')
