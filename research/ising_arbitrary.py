"""Exact shared-handlebody vs Haar trace distances. Python 3 + SymPy.
Run without arguments for checks, or pass g t, e.g. 2 8.
"""
from collections import Counter, defaultdict, deque
from itertools import combinations_with_replacement, combinations
from math import comb, factorial, prod
import sys
import sympy as sp


def moves(g):
    for i in range(g):
        yield 'S', 1 << i
        yield 'T', 1 << i
        if i:
            yield 'T', 3 << (i-1)


def step(q, move, g):
    # q=(a,b); a_i=1 for sigma, b_i=1 for minus or epsilon leg.
    a, b = q >> g, q % (1 << g)
    op, mask = move
    if op == 'S':
        f = (a ^ b) & mask
        return q ^ (f << g) ^ f, -2*int(bool(a & b & mask))
    if (a & mask).bit_count() % 2:
        return q, 1
    return q ^ mask, 0


def walk(ray, move, g):
    ans = {}
    for q, phase in ray.items():
        u, h = step(q, move, g)
        ans[u] = (phase+h) % 16
        assert ((u >> g) & u).bit_count() % 2 == 0
    c = ans[min(ans)]
    return {q: (ans[q]-c) % 16 for q in sorted(ans)}


def orbit(g, full=False):
    todo = deque([{q: 0 for q in range(2**g)}])
    seen = {}
    while todo:
        a = todo.popleft()
        key = tuple(a.items()) if full else tuple(a)
        if key in seen:
            continue
        seen[key] = a
        for op in moves(g):
            todo.append(walk(a, op, g))
    return list(seen.values())


def family(g):
    return prod(2**j+1 for j in range(1,g+1))


def ray_count(g):
    return family(g)*2**(3*g+2*comb(g,2)+comb(g,3))


def rows(g,t):
    # A multiset contributes in every support where it occurs, only once per support.
    m = 2**g
    reps = orbit(g)
    assert len(reps) == family(g)
    by_occ = defaultdict(dict)
    for j,ray in enumerate(reps):
        for occ in combinations_with_replacement(ray,t):
            by_occ[occ][j] = sum(ray[x] for x in occ) % 16
    tests = [sum(1 << i for i in J) for r in range(1, min(3,2*g)+1)
             for J in combinations(range(2*g),r)]
    # Equivalent to all parity tests via the integer XOR expansion mod 8.
    codes = {x: tuple((x&a).bit_count() % 2 for a in tests)
             for ray in reps for x in ray}
    blocks = defaultdict(list)
    for occ, h in by_occ.items():
        key = tuple(sum(u)%8 for u in zip(*(codes[x] for x in occ)))
        weight = factorial(t)//prod(factorial(c) for c in Counter(occ).values())
        blocks[key].append((weight,h))
    return blocks, len(reps)*m**t, comb(m*(m+1)//2+t-1,t)


def signed(block):
    phase = {}
    for _,h in block:
        for j,x in h.items():
            phase.setdefault(j,x)
    ans = []
    for w,h in block:
        assert all((x-phase[j])%8 == 0 for j,x in h.items())
        ans.append((w,{j: (-1)**(((x-phase[j])%16)//8) for j,x in h.items()}))
    return ans


def polynomials(blocks):
    """Integer blocks, choosing the smaller of row and column problems."""
    x = sp.Symbol('x')
    counts = Counter()
    for block in blocks.values():
        rows = signed(block)
        if len(rows) == 1:
            w,h = rows[0]
            counts[x-w*len(h)] += 1
            continue
        cols = sorted(set().union(*(h.keys() for _,h in rows)))
        B = sp.Matrix([[h.get(j,0) for j in cols] for _,h in rows])
        W = sp.diag(*(w for w,_ in rows))
        G = W*B*B.T if B.rows <= B.cols else B.T*W*B
        for p,e in sp.factor_list(G.charpoly(x).as_expr(),x)[1]:
            if p != x:
                counts[p] += e
    return counts


def exact(g,t):
    assert g >= 1 and t >= 1
    blocks, scale, D = rows(g,t)
    pol = polynomials(blocks)
    x = sp.Symbol('x')
    total, rank, overlap = 0,0,0
    cut = sp.Rational(scale,D)
    for p,c in pol.items():
        f = sp.Poly(p,x)
        total -= c*f.nth(f.degree()-1)
        rank += c*f.degree()
        for val in sp.polys.polytools.all_roots(f, radicals=False):
            overlap += c*min(val,cut)
    assert total == scale and rank <= min(ray_count(g),D)
    diag = sum(min(w*len(h),cut) for b in blocks.values() for w,h in b)
    return (1-sp.sympify(overlap)/scale,1-sp.sympify(diag)/scale,rank,
            len(blocks),max(map(len,blocks.values())))


def verify_eight():
    # Directly average all 3840 rays on the two interfering occupation types.
    # No parity/character blocking is used in this check.
    full = orbit(2, True)
    assert len(full) == 3840
    pairs, pure = Counter(), Counter()
    for ray in full:
        x = {q: (-1)**h for q,h in ray.items()}
        for a in x:
            for b in x:
                pure[a,b] += x[a]*x[b]
        y = {p: sum(ray[q] for q in p) % 4 for p in combinations(ray,2)}
        for a in y:
            for b in y:
                pairs[a,b] += (1,sp.I,-1,-sp.I)[(y[a]-y[b])%4]
    for table, size, eig in [(pure,10,{12:5,0:5}), (pairs,45,{3:30,0:15})]:
        keys = sorted(set(i for i,j in table))
        assert len(keys) == size
        mat = sp.Matrix([[table[i,j] for j in keys] for i in keys])/256
        assert mat.eigenvals() == eig
    a,b,rank,_,_ = exact(2,8)
    assert rank == 2090 and a-b == sp.Rational(3,4862)
    assert a == 1-sp.Rational(1995,24310)-sp.Rational(1500,983040)


def checks():
    for g in (1,2,3):
        m = 2**g
        d = m*(m+1)//2
        assert exact(g,1)[0] == 0
        assert exact(g,2)[0] == sp.Rational(1,m)-sp.Rational(2,d+1)
        assert exact(g,3)[0] == (sp.Rational(3,20) if g==1 else
            sp.Rational((d-1)*m**2,4*(d+1)*(d+2)))
    assert len(orbit(1,True)) == 24
    verify_eight()
    for g,t in [(1,7),(1,8),(1,10),(1,16),(2,4),(2,7),(2,8),(2,9)]:
        r = exact(g,t)
        print(g,t, r, float(r[0]))


if __name__ == '__main__':
    if len(sys.argv)==1:
        checks()
    else:
        ans = exact(*map(int,sys.argv[1:]))
        print('distance, diagonal TV, rank, signatures, max rows:', ans)
        print('distance:',sp.N(ans[0],16))
