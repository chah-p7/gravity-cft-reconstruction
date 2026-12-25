"""Exact finite-state Hilbert series and Ising distances. Python 3.10+ and SymPy."""
from collections import defaultdict, Counter
from math import comb, prod
from itertools import combinations, combinations_with_replacement
import sympy as sp
from ising_arbitrary import orbit, ray_count, polynomials


def setup(g):
    reps = orbit(g)
    bits = [sum(1 << i for i in I) for k in (1,2,3)
            for I in combinations(range(2*g),k)]
    letters = {x:(tuple((x&a).bit_count()%2 for a in bits),
                  {j:r[x] for j,r in enumerate(reps) if x in r})
               for x in set().union(*reps)}
    return letters, {((0,)*len(bits),tuple((j,0) for j in range(len(reps)))):1}


def step(states, letters):
    new = Counter()
    for (s,h),count in states.items():
        for a,b in letters.values():
            z = [(j,v+b[j]) for j,v in h if j in b]
            if z:
                key = (tuple((u+v)%8 for u,v in zip(s,a)),
                       tuple((j,v%16) for j,v in z))
                new[key] += count
    return new


def blocks(states):
    ans = defaultdict(list)
    for (s,h),count in states.items():
        ans[s].append((count,dict(h)))
    from ising_arbitrary import signed
    for s,group in ans.items():
        acc = Counter()
        for w,h in signed(group):
            first = next(iter(h.values()))
            acc[tuple((j,0 if v==first else 8) for j,v in h.items())] += w
        ans[s] = [(w,dict(k)) for k,w in acc.items()]
    return ans


def rank(states):
    from ising_arbitrary import signed
    ans = 0
    for group in blocks(states).values():
        if len(group)==1:
            ans += 1
            continue
        hs = [h for _,h in signed(group)]
        cols = set().union(*hs)
        ans += sp.Matrix([[h.get(j,0) for j in cols] for h in hs]).rank()
    return ans


def hilbert(g):
    letters, states = setup(g)
    a = []
    for t in range(8*g+2+3*comb(g,2)+comb(g,3)):
        a.append(rank(states))
        if a[-1] == ray_count(g):
            return a  # last entry repeats forever
        states = step(states,letters)
    raise AssertionError("interpolation bound exceeded")


def distance(g,t):
    assert g>=1 and t>=0
    letters, states = setup(g)
    for _ in range(t):
        states = step(states,letters)
    C = len(orbit(g))*2**(g*t)
    D = comb(comb(2**g+1,2)+t-1,t)
    x = sp.Symbol("x")
    overlap = total = n = 0
    for p,c in polynomials(blocks(states)).items():
        f = sp.Poly(p,x)
        total -= c*f.nth(f.degree()-1)
        n += c*f.degree()
        overlap += c*sum(min(v,sp.Rational(C,D)) for v in f.all_roots(radicals=False))
    assert total == C and n == rank(states)
    return 1-sp.sympify(overlap)/C


def obstruction():
    A = [0,1,2,4,8,16]
    B = [31^a for a in A]
    assert not set(A).intersection(B)
    for v in range(32):
        assert 2*sum((x&v).bit_count()%2 for x in A)%8 == 2*sum(
            (x&v).bit_count()%2 for x in B)%8
    # Enumerate odd six-bit vectors minimizing pair separation.
    assert {x.bit_count() for x in range(64) if x.bit_count()%2 and
            x.bit_count()*(6-x.bit_count())==5} == {1,5}
    from itertools import product
    assert [v for v in product(range(3),repeat=6)
            if all((sum(v)-2*i)%8==0 for i in v)] == [(0,)*6,(2,)*6]


def genus_two_certificate():
    # Degree eight generators on the support complex.
    reps = orbit(2)
    Q = sorted(set().union(*reps))
    gens = []
    for v in range(16):
        pairs = [(x,x^v) for x in Q if x^v in Q and x<=x^v]
        if not pairs:
            continue
        a = sp.Matrix([[sp.I**((ray[x]+ray[y])%4) if x in ray and y in ray
                        else 0 for x,y in pairs] for ray in reps])
        for z in a.nullspace():
            assert all(w.is_Integer for w in z)
            gens.append({tuple(sorted(p*4)):int(w) for p,w in zip(pairs,z) if w})
    assert len(gens)==20
    def admissible(t):
        return {u for r in reps for u in combinations_with_replacement(sorted(r),t)}
    H = hilbert(2)
    prime = 101
    for t in range(8,len(H)+1):
        rows = admissible(t)
        piv = {}
        for u in admissible(t-8):
            for f in gens:
                b = {}
                for v,w in f.items():
                    x = tuple(sorted(u+v))
                    if x in rows:
                        b[x] = w%prime
                while b:
                    k = min(b)
                    if k not in piv:
                        z = pow(b[k],-1,prime)
                        piv[k] = {x:w*z%prime for x,w in b.items()}
                        break
                    z = b[k]
                    for x,w in piv[k].items():
                        v = (b.get(x,0)-w*z)%prime
                        if v:
                            b[x] = v
                        else:
                            b.pop(x,None)
        print(t,len(rows),len(piv),len(rows)-len(piv),H[min(t,len(H)-1)])
        assert len(rows)-len(piv)==H[min(t,len(H)-1)]


if __name__ == "__main__":
    obstruction()
    for g in (1,2):
        print(g,hilbert(g),flush=True)
    genus_two_certificate()
    for g in (1,2):
        vals = [distance(g,t) for t in range(1,14)]
        assert vals[-1] == 1-sp.Rational(ray_count(g),comb(comb(2**g+1,2)+12,13))
        print(g,vals)
