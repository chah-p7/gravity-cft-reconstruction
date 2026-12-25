"""Finite sanity checks. The asymptotic proof is in Ising_Quadratic_zh.md."""
from fractions import Fraction as F
from math import comb
from itertools import combinations


def margins():
    delta = F(1,10**9)
    alpha = F(1,10**14)
    tau, rho, c = alpha/1000, alpha**4, alpha**7
    m = 1 - 2006*10*delta
    s = F(5,1000)
    assert m > F(99997,100000)
    assert F(1001,1000)**4*(1+10*delta)-m < s
    assert m-7*s > F(9,10)
    assert 13*alpha - delta/2*((1-rho)/2-alpha) < -delta/8
    assert rho < delta*alpha*tau/24
    assert 2*delta*c/alpha < rho
    assert 2*(tau+rho)<F(1,1000)
    assert 4*c < alpha**2/10000
    assert 330*c < F(1,10**6)


def binary_length(g):
    sets = [sum(1<<i for i in s) for r in (1,2,3)
            for s in combinations(range(g),r)]
    atoms = [sum(1<<j for j,s in enumerate(sets) if x&s == s)
             for x in range(1<<g)]
    seen = {0}
    sizes = [1]
    while len(seen) < 2**len(sets):
        nxt = {x^a for x in seen for a in atoms}
        assert len(nxt) > len(seen)
        sizes.append(len(nxt)-len(seen))
        seen = nxt
    return len(sizes)-1,sizes


if __name__ == "__main__":
    margins()
    for g in range(1,5):
        length,profile = binary_length(g)
        assert length <= comb(g,3)+comb(g,2)+g
        print(g,length,profile)
    print("checks passed")
