"""Integer certificates for Ising generator and moment bounds. Python 3.10+."""
from math import comb
from itertools import combinations


def phase_bits(g):
    return 3*g + 2*comb(g,2) + comb(g,3)


def upper(g):
    return g+1 + comb(g-1,2) + comb(g,2) + 2*(g-1) + 7*g


def certificate(g,n,k):
    return (n >= g+4 and
            n*(g-(n-1).bit_length())-1 > phase_bits(g) and
            sum(comb(n,j) for j in range(2,k+1,2)) < 2**(g-2))


def explicit(r):
    # Boolean monomial embedding, viewed as a matrix of bit-packed columns.
    n = 3*r+1
    cols = []
    for k in range(1,r+1):
        for S in combinations(range(n),k):
            mask = sum(1<<j for j in S)
            cols.append(sum(1<<x for x in range(2**n) if x&mask==mask))
    def phase_check(c):
        for i,x in enumerate(c):
            assert x.bit_count()%8==0
            for j in range(i):
                y = x&c[j]
                assert y.bit_count()%4==0
                for k in range(j):
                    assert (y&c[k]).bit_count()%2==0
    phase_check(cols)
    cols[n] ^= (1<<(2**n))-1
    phase_check(cols)
    return len(cols),2**n,2**(r+1)


def interpolate(g,target):
    words = []
    for r,scale in [(3,1),(2,1),(2,2)]:
        for prefix in combinations(range(g-1),r-1):
            S = set(prefix)
            for j in range(prefix[-1]+1,g):
                key = prefix+(j,)
                delta = target[key]-sum(set(key)<=v for v in words)
                assert delta%scale == 0
                if delta//scale%2:
                    S.add(j)
            if len(S)>=r:
                if r==2 and scale==1:
                    words.extend([{prefix[0],j} for j in S if j!=prefix[0]])
                else:
                    words.extend([S]*scale)
    for i in range(g):
        words.extend([{i}]*((target[(i,)]-sum(i in v for v in words))%8))
    for key,v in target.items():
        assert (sum(set(key)<=w for w in words)-v)%(2**(4-len(key)))==0
    assert len(words) <= upper(g)-g-1


def test_interpolation():
    from random import Random
    rng = Random(17)
    for g in range(1,11):
        keys = [s for i in (1,2,3) for s in combinations(range(g),i)]
        for _ in range(50):
            interpolate(g,{s:rng.randrange(2**(4-len(s))) for s in keys})


def moment_test():
    # g=2: character (-1)^a on phases a*x+b*y+2*c*x*y.
    from collections import Counter
    for t in range(1,5):
        visible = False
        for x in range(-t,t+1):
            counts = Counter((a*x+4*a)%8 for a in range(8))
            visible |= any(counts[i]!=counts[i+4] for i in range(4))
        assert visible == (t==4)


if __name__ == "__main__":
    for g,n,d in [(128,3087,16),(175,5611,20),(256,11693,26),
                  (512,45367,46),(1024,178414,82),(4096,2813364,278)]:
        assert certificate(g,n,d-1)
        print(g,n,d,(phase_bits(g)-1)//(2*g),upper(g))
    for r in (2,3):
        print("explicit",r,explicit(r))
    test_interpolation()
    moment_test()
    print("checks passed")
