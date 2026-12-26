"""Exact torus RT checks. No claims about a hyperbolic torus saddle."""
from collections import deque
from itertools import product
from fractions import Fraction as Q

identity = ((0,1,2),(0,0,0))
S = ((0,2,1),(0,0,0))
T = ((1,0,2),(0,0,1))


def mul(g,h):
    p,a = g
    q,b = h
    vals = [(b[i]+a[q[i]])%16 for i in range(3)]
    return tuple(p[q[i]] for i in range(3)),tuple((x-vals[0])%16 for x in vals)


def group():
    seen = {identity}
    todo = deque(seen)
    while todo:
        h = todo.popleft()
        for g in (S,T):
            k = mul(g,h)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return seen


def channel_phases(power):
    """Exponents mod 16 for the symmetric, antisymmetric and sigma channels.

    In the spin basis T exchanges the first two rays with equal phases.
    A power either exchanges or fixes them. The antisymmetric eigenvalue
    acquires a minus sign only for an exchange.
    """
    perm, phase = power
    if perm not in ((0, 1, 2), (1, 0, 2)) or phase[0] != phase[1]:
        raise ValueError('not diagonal in the Ising channel basis')
    return (0, 8*perm[0], (phase[2]-phase[0]) % 16)


def check():
    if not __debug__:
        raise SystemExit('Checks require assertions; omit -O.')
    G = group()
    assert len(G) == 384, f'projective group has {len(G)} elements, not 384'
    inv = {a:next(b for b in G if mul(a,b)==identity) for a in G}
    for a in G:
        for b,c in product([S,T],repeat=2):
            assert mul(mul(a,b),c)==mul(a,mul(b,c))
            r = mul(c,mul(a,inv[b]))
            assert mul(r,b)==mul(c,a)
    # Average |Y^* U X|^2, compare every monomial coefficient in Z[theta].
    for i,j,k,l in product(range(3),repeat=4):
        coeff = [0]*8
        for p,h in G:
            if p[i]==k and p[j]==l:
                n=(h[i]-h[j])%16
                coeff[n%8] += 1 if n<8 else -1
        assert coeff == [len(G)//3*int(i==j and k==l)]+[0]*7
    # Use the actual powers of the generator for both order and echo.
    powers = [identity]
    for _ in range(16):
        powers.append(mul(T, powers[-1]))
    assert powers[16] == identity and powers[8] != identity
    assert len(set(powers[:16])) == 16
    weights = [Q(1, 3)]*3
    coeff = [0]*8
    for n, power in enumerate(powers[:16]):
        phases = channel_phases(power)
        assert phases == tuple(n*x % 16 for x in channel_phases(T))
        for i, j in product(range(3), repeat=2):
            r = (phases[i]-phases[j]) % 16
            coeff[r % 8] += weights[i]*weights[j]*(1 if r < 8 else -1)/16
    assert coeff == [Q(1, 3)]+[0]*7
    print(len(G),"projective elements; all 81 average coefficients and twist echo passed")


if __name__=="__main__":
    check()
