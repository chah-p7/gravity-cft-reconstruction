"""Exact checks for a marked Berry obstruction. Run with Python 3 and SymPy.
This tests a finite model, not the general representability theorem.
"""
from itertools import combinations, product
from sympy import Matrix, Rational, I, eye, zeros, simplify
from math import pi
from cmath import phase

# Vertices 2j and 2j+1 are plus/minus the j-th coordinate axis.
axes = [eye(3)[:, j] for j in range(3)]
xyz = [s * x for x in axes for s in (1, -1)]
pauli = [Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]),
         Matrix([[1, 0], [0, -1]])]
P = [(eye(2) + s * a)/2 for a in pauli for s in (1, -1)]
for p in P:
    assert p*p == p and p.H == p and p.trace() == 1
faces = list(product((0, 1), (2, 3), (4, 5)))
def closure(facets):
    return [sorted({s for f in facets for s in combinations(f, d + 1)})
            for d in range(max(map(len, facets)))]
sphere = closure(faces)
ball = closure([(6,) + f for f in faces])  # center placed first
def differential(S, degree):
    low = {s: i for i, s in enumerate(S[degree-1])}
    D = zeros(len(low), len(S[degree]))
    for j, s in enumerate(S[degree]):
        for i in range(len(s)):
            face = s[:i] + s[i+1:]
            if face in low:
                D[low[face], j] += (-1)**i
    return D
def betti(S):
    D = [differential(S, k) for k in range(1, len(S))]
    for a, b in zip(D, D[1:]):
        assert a*b == zeros(a.rows, b.cols)
    ranks = [0] + [a.rank() for a in D] + [0]
    return [len(s) - ranks[i] - ranks[i+1] for i,s in enumerate(S)]
relative = [[s for s in level if 6 in s] for level in ball]
assert betti(sphere) == [1, 0, 1]
assert betti(ball) == [1, 0, 0, 0]
assert betti(relative) == [0, 0, 0, 1]
print('Betti S2, B3, (B3,S2):', betti(sphere), betti(ball), betti(relative))

# Oriented face cochain from three rank-one projectors. The phase is
# exactly sign(det)*pi/4, hence the normalized flux is sign(det)/8.
def oriented(f):
    return Matrix.hstack(*(xyz[i] for i in f)).det()
flux = {}
for a,b,c in sphere[2]:
    f = (a,b,c)
    amp = simplify((P[a]*P[b]*P[c]).trace())
    sign = oriented(f)
    assert amp == (1 + I*sign)/4
    assert abs(phase(complex(amp)) - float(sign)*pi/4) < 1e-13
    flux[f] = sign * Rational(1,8)
z = Matrix([oriented(f) for f in sphere[2]])
alpha = Matrix([flux[f] for f in sphere[2]])
assert differential(sphere, 2)*z == zeros(len(sphere[1]),1)
assert z.dot(alpha) == 1
# Split the octahedron at the equator. The flux is exact on each cap.
# On the overlap, the difference of the two primitives has winding one.
caps = [closure([f for f in faces if pole in f]) for pole in (4, 5)]
equator = [sorted(set(u) & set(v)) for u, v in zip(*caps)][:2]
assert all(betti(cap) == [1, 0, 0] for cap in caps)
assert betti(equator) == [1, 1]
potentials = []
for pole, cap in zip((4, 5), caps):
    A = {e: flux.get(e + (pole,), 0) for e in cap[1]}
    assert differential(cap, 2).T * Matrix([A[e] for e in cap[1]]) == Matrix(
        [flux[f] for f in cap[2]])
    potentials.append(A)
cycle = Matrix([oriented(e + (4,)) for e in equator[1]])
assert differential(equator, 1) * cycle == zeros(len(equator[0]), 1)
wind = Matrix([potentials[0][e] - potentials[1][e] for e in equator[1]])
assert cycle.dot(wind) == 1
assert differential(equator, 1).T.row_join(wind).rank() == 4
# Chainwise exact Mayer-Vietoris sequence, using the chosen subcomplexes.
for d in range(3):
    north, south = (cap[d] for cap in caps)
    common = equator[d] if d < 2 else []
    inc = zeros(len(north) + len(south), len(common))
    add = zeros(len(sphere[d]), len(north) + len(south))
    for j, s in enumerate(common):
        inc[north.index(s), j] = 1
        inc[len(north) + south.index(s), j] = -1
    for j, s in enumerate(north + south):
        add[sphere[d].index(s), j] = 1
    assert add * inc == zeros(add.rows, inc.cols)
    assert inc.rank() == inc.cols and add.rank() == add.rows
    assert inc.rank() + add.rank() == add.cols
print('Mayer-Vietoris exact, overlap winding / sphere charge:', cycle.dot(wind), z.dot(alpha))
# Extension by zero, then coboundary, realizes the connecting class.
D3 = differential(ball, 3)
a_ext = Matrix([flux.get(f,0) for f in ball[2]])
z_rel = Matrix([oriented(f[1:]) for f in ball[3]])
assert differential(relative,3)*z_rel == zeros(len(relative[2]),1)
obstruction = D3.T*a_ext
assert z_rel.dot(obstruction) == 1
R3t = differential(relative,3).T
assert R3t.row_join(obstruction).rank() == R3t.rank() + 1
# Changing extensions by an arbitrary relative cochain leaves the pairing.
assert z_rel.T * R3t == zeros(1, R3t.cols)
print('Boundary charge / connecting class:', z.dot(alpha), z_rel.dot(obstruction))
# Control case: a globally constant ground line has zero face phase.
assert (P[0]**3).trace() == 1
# Static scalar channels alone miss the nonzero degree-two map.
assert betti(sphere)[0] == betti(ball)[0] and betti(sphere)[2] != betti(ball)[2]
print('All exact checks passed.')

