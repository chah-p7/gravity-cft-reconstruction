"""Exact two-boundary sewing in Z[theta], theta^8 = -1. Python 3.10+."""
from collections import Counter
from math import prod, comb
from fractions import Fraction as Q
from itertools import product, combinations


def gauss(g,r):
    return prod(2**(g-i)-1 for i in range(r))//prod(2**i-1 for i in range(1,r+1))


def count(g,r):
    h = g-r
    return gauss(g,r)*2**(h*(h+1)//2)


def phase_size(g):
    return 2**(3*g+2*comb(g,2)+comb(g,3))


def norm_square(phases):
    out = [0]*8
    for x in phases:
        for y in phases:
            j = (x-y)%16
            out[j%8] += 1 if j<8 else -1
    # a + b sqrt(2), since sqrt(2)=theta^2-theta^6
    a,b = out[0],out[2]
    assert out == [a,0,b,0,0,0,-b,0]
    return a,b


def histogram(g):
    hist = Counter()
    for r in range(g+1):
        masks = [sum(1<<j for j in a) for i in (1,2,3)
                 for a in combinations(range(r),i)]
        values = [range(0,8,2**(x.bit_count()-1)) for x in masks]
        multiplicity = count(g,r)*phase_size(g)//phase_size(r)
        for v in product(*values):
            f = [2*sum(c for m,c in zip(masks,v) if x&m==m) for x in range(1<<r)]
            hist[norm_square(f)] += multiplicity
    return hist


def power(a,b,t):
    u,v = 1,0
    while t:
        if t%2:
            u,v = u*a+2*v*b,u*b+v*a
        a,b = a*a+2*b*b,2*a*b
        t //= 2
    return u,v


def purity(g,t,H=None):
    assert g>=1 and t>=1
    H = histogram(g) if H is None else H
    a = b = 0
    for (x,y),n in H.items():
        u,v = power(x,y,t)
        a += n*u
        b += n*v
    assert b == 0
    return Q(a,H.total()*4**(g*t))


def check():
    from ising_arbitrary import orbit,ray_count,rows,signed
    for g in (1,2):
        H = histogram(g)
        assert H.total()==ray_count(g)
        direct = Counter(norm_square([v for k,v in ray.items() if k<2**g])
                         for ray in orbit(g,True))
        assert H==direct
        print(g,sorted(H.items()))
        for t in (1,2,3,4,8,9):
            groups,C,_ = rows(g,t)
            sq = 0
            for block in groups.values():
                b = signed(block)
                for w,x in b:
                    for z,y in b:
                        J = x.keys() & y.keys()
                        entry = sum(x[i]*y[i] for i in J)
                        assert abs(entry)==len(J)
                        sq += w*z*entry**2
            assert purity(g,t,H) == Q(sq,C*C)
            print(t,purity(g,t,H))


if __name__=='__main__':
    check()
