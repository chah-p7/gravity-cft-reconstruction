"""Exact checks for proofs/03a-relative-composition.md. Run with Python and SymPy."""
import sympy as s
from functools import lru_cache

x, y = s.symbols("x y")

@lru_cache(None)
def moment(n):
    if n < 2:
        return [s.Integer(1), -y][n]
    return s.expand((n-1)*moment(n-2)/2 - y*moment(n-1))

def D(f, z, S):
    return s.diff(f, z)-s.diff(S, z)*f

def push(f):
    return s.expand(sum(c*moment(n) for (n,), c in s.Poly(f, x).terms()))

S = x**2 + 2*x*y + 3*y**2
for n in range(12):
    f = x**n*(y**3+1)
    assert push(D(f,x,S)) == 0
    assert s.expand(push(D(f,y,S))-D(push(f),y,2*y**2)) == 0

T = x**4/4 + x*y + y**2/2
def reduce_x(f):
    p = s.Poly(f, x)
    while p.degree() >= 3:
        p = s.Poly(s.expand(p.as_expr()+D(p.LC()*x**(p.degree()-3),x,T)), x)
    return s.expand(p.as_expr())

for n in range(12):
    f = x**n*(1+y**3)
    assert reduce_x(D(f,x,T)) == 0
    assert reduce_x(D(f,y,T)-D(reduce_x(f),y,T)) == 0
assert [reduce_x(D(x**i,y,T)) for i in range(3)] == [-x-y,-x**2-x*y,y-x**2*y]
u = s.Symbol("u")
assert s.expand(T.subs(y,u-x)-u**2/2) == x**4/4-x**2/2
print("Passed: Gaussian and quartic Ward and residual derivative checks, x degrees 0..11")
