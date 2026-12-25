"""Exact eighth moment via relative cutting. Python 3.10+, standard library."""
from math import comb, prod, factorial
from fractions import Fraction as F
from functools import cache


def iso(g, r):
    return prod(4**(g-i)-1 for i in range(r)) // prod(2**j-1 for j in range(1,r+1))


@cache
def span(r):
    return comb(2**r+7,8)-sum(
        2**(r-j)*prod(2**(r-i)-1 for i in range(j)) //
        prod(2**k-1 for k in range(1,j+1))*span(j) for j in range(r))


def eight(g):
    assert g >= 1
    m = 2**g
    D = comb(m*(m+1)//2+7,8)
    rows = sum(iso(g,r)*comb(2**(g-r)+1,2)*span(r) for r in range(min(g,7)+1))
    nulls = sum(iso(g,r)*(4**(g-r)-1)//3 for r in range(min(g,3)+1))
    rank = rows-nulls
    if g >= 3:
        return 1-F(rank,D), 1-F(rows,D), rank, nulls
    # Small genera have some nonzero eigenvalues below the Haar cutoff.
    C = m**8*prod(2**i+1 for i in range(1,g+1))
    common = spin = F()
    for r in range(g+1):
        M = 2**(g-r)
        d = comb(M+1,2)
        p = (M+1)*(M+2)//6
        c = prod(2**i+1 for i in range(g-r))
        b = factorial(8)//factorial(8>>r)**(1<<r)
        mass = F(d*b*c,C)
        common += iso(g,r)*min(mass,F(p,D))
        spin += iso(g,r)*min(mass,F(d,D))
    # Nonuniform pairs and nonuniform rank-two occupations.
    other = comb(comb(m+1,2),2)*2*sum(min(F(comb(8,k)*prod(
        2**i+1 for i in range(g-1)),C), F(1,D)) for k in (1,2,3))
    if g == 2:
        other += F(15*(span(2)-1),D)
    return 1-common-other, 1-spin-other, rank, nulls


def check():
    for g in range(3,9):
        m = 2**g
        D = comb(m*(m+1)//2+7,8)
        C = m**8*prod(2**i+1 for i in range(1,g+1))
        for r in range(min(g,7)+1):
            assert D*factorial(8)*prod(2**i+1 for i in range(g-r)) > C*factorial(8-r)
    assert eight(2) == (F(36500121,39829504),F(36475545,39829504),2090,20)
    assert eight(1)[0] == eight(1)[1]
    for g in range(1,9):
        print(g,*eight(g))


def compare_three():
    # Independent support enumeration with all phases before quotienting.
    from ising_arbitrary import orbit
    from itertools import combinations, combinations_with_replacement
    from collections import defaultdict
    import sympy as sp
    reps = orbit(3)
    seen = set()
    grouped = defaultdict(dict)
    for j, ray in enumerate(reps):
        seen.update(combinations_with_replacement(sorted(ray),8))
        for k in (1,2,4,8):
            for a in combinations(sorted(ray),k):
                W = tuple(sorted(x^a[0] for x in a))
                if any(x^y not in W for x in W for y in W):
                    continue
                grouped[W].setdefault(a,{})[j] = (8//k)*sum(ray[x] for x in a)
    nulls = 0
    for W, cols in grouped.items():
        M = 8//len(W)
        assert len(cols) == comb(M+1,2)
        B = sp.zeros(len(cols),len(reps))
        ref = {}
        for i,h in enumerate(cols.values()):
            for j,v in h.items():
                delta = v-ref.setdefault(j,v)
                assert delta%8 == 0
                B[i,j] = (-1)**((delta%16)//8)
        G = B*B.T
        p = (M+1)*(M+2)//6
        assert G.rank() == p and G*G == G*(G.trace()/p)
        nulls += len(cols)-p
    assert (len(seen)-nulls,nulls) == eight(3)[2:]
    print("g=3 verified",len(seen),len(grouped),nulls)


if __name__ == '__main__':
    check()
    import sys
    if "--compare" in sys.argv:
        compare_three()
