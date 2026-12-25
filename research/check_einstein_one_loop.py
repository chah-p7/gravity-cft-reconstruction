"""Independent even/odd circle and Poisson sums. Standard library."""
from decimal import Decimal as D, getcontext
getcontext().prec = 55
pi = D("3.1415926535897932384626433832795028841971693993751")
q = (-2*pi).exp()
p = (-2*pi*D(2).sqrt()).exp()

def product(N):
    z = D(1)
    for n in range(1, N+1):
        z *= ((1-q**n)*(1+p**n)/((1+q**n)*(1-p**n)))**2
    return 1/z

def poisson(N):
    # Sum over spatial momenta first, then odd winding.
    return (4*sum((q**r/(1-q**r)-p**r/(1-p**r))/r
                   for r in range(1, 2*N, 2))).exp()

def tail(N):
    return 4*q**(N+1)/((1-q)*(1-q**2))

for N in [1, 2, 4, 8, 16]:
    z = product(N)
    print(N, z, tail(N))
    assert z > 1
    assert abs(z.ln()-poisson(20).ln()) <= tail(N)+D("1e-50")

# Dimensions of the invariant character spaces on a half turn.
signs = (1,1,-1,-1)
assert sum(signs)==0
assert sum(x*y for i,x in enumerate(signs) for y in signs[i:])==2
