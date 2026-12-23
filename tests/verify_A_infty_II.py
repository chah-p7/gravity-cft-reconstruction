"""Exact finite checks for the relative trace manuscript. Python 3.10+, standard library only.
Cohomological degree in the paper is minus the integer weight used here.
No finite rank calculation establishes the infinite-category equivalence.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import defaultdict
from math import prod

def sign(d):
    return (-1)**(d%2)

def rank(columns):
    pivots={}
    for column in columns:
        v={i:F(x) for i,x in column.items() if x}
        while v:
            i=max(v)
            if i not in pivots:
                pivots[i]={j:y/v[i] for j,y in v.items()}
                break
            c=v[i]
            for j,y in pivots[i].items():
                x=v.get(j,0)-c*y
                if x:
                    v[j]=x
                else:
                    v.pop(j,None)
    return len(pivots)

def mul(a,b):
    if set(a)&set(b):
        return 0,()
    return sign(sum(x>y for x in a for y in b)),tuple(sorted(a+b))

def differential(m,dgen):
    v=defaultdict(int)
    for i,x in enumerate(m):
        if x not in dgen:
            continue
        k,a=mul(m[:i],dgen[x])
        l,b=mul(a,m[i+1:])
        if k*l:
            v[b]+=sign(i)*k*l
    return {x:a for x,a in v.items() if a}

def basis(letters):
    return [m for i in range(len(letters)+1) for m in combinations(sorted(letters),i)]

def twice(v,d):
    r=defaultdict(int)
    for m,k in v.items():
        for n,l in d(m).items():
            r[n]+=k*l
    return {x:k for x,k in r.items() if k}

def grassmann():
    w=dict(a=1,b=1,c=3,u=1,z=7)
    dims=[]
    for t in (0,1):
        dg={'c':('a','b')}
        if t:
            dg['z']=('a','b','c','u')
        d=lambda m:differential(m,dg)
        groups=defaultdict(list)
        for m in basis(w):
            n=sum(w[i] for i in m)
            groups[n].append(m)
            assert all(sum(w[i] for i in s)==n-1 for s in d(m))
            assert not twice(d(m),d)
        h=len(groups[6])-sum(rank(d(m) for m in groups[i]) for i in [6,7])
        dims.append(h)
    assert dims==[1,0]
    print('E0 and E1: H^-6 dimensions',dims)

def bar():
    weights=dict(a=1,b=1,c=3)
    dg={'c':('a','b')}
    weight=lambda m:sum(weights[i] for i in m)
    alphabet=basis(weights)[1:]
    def words(n):
        if n==0:
            yield ()
        for a in alphabet:
            r=n-1-weight(a)
            if r>=0:
                for tail in words(r):
                    yield (a,)+tail
    def d(word):
        out=defaultdict(int)
        p=0
        for j,m in enumerate(word):
            for v,f in differential(m,dg).items():
                out[word[:j]+(v,)+word[j+1:]]-=sign(p)*f
            if j+1<len(word):
                k,mulword=mul(m,word[j+1])
                if k:
                    out[word[:j]+(mulword,)+word[j+2:]]+=sign(p+weight(m))*k
            p+=1+weight(m)
        return {m:k for m,k in out.items() if k}
    for n in range(11):
        for word in words(n):
            assert all(sum(1+weight(m) for m in target)==n-1 for target in d(word))
            assert not twice(d(word),d)
    z={(('a',),('b',)):1,(('c',),):-1}
    assert not twice(z,d)
    bdy=[d(w) for w in words(5)]
    assert rank(bdy+[z])==rank(bdy)+1
    h=len(list(words(4)))-rank(d(w) for w in words(4))-rank(bdy)
    assert h==4
    print('Bar: d^2=0 through weight 10, z closed and non-boundary, dim H^-4 =', h)

def simplexes(n,m,q):
    for vertices in combinations(range(n+1),q+1):
        for colors in combinations_with_replacement(range(m+1),q+1):
            yield tuple(zip(vertices,colors))
def boundary(s):
    return {s[:i]+s[i+1:]:sign(i) for i in range(len(s))}
def cubes():
    count=0
    for n in range(6):
        for m in range(n+1):
            groups=[list(simplexes(n,m,q)) for q in range(n+1)]
            ranks=[rank(boundary(s) for s in group) for group in groups]+[0]
            assert ranks[0]==1
            for q,group in enumerate(groups):
                assert len(group)==ranks[q]+ranks[q+1]
                assert all(not twice(boundary(s),boundary) for s in group)
            count+=1
    print('Amitsur indexing complexes: reduced rational homology zero for',count,'cases 0<=m<=n<=5')

def clock():
    # Finite step functions with arbitrary colors; restricting time windows
    # computes exact averages. Check invariance under splitting one interval.
    a=(F(1,4),F(1,2),F(1,4))
    b=(F(1,4),F(1,5),F(3,10),F(1,4))
    def read(parts,labels):
        from math import factorial
        total=F(0)
        for js in combinations_with_replacement(range(len(parts)),3):
            vals=tuple(labels[j] for j in js)
            coefficient=11*vals[0]-3*vals[1]+7*vals[2]+1
            measure=prod(parts[j] for j in js)/prod(factorial(js.count(j)) for j in set(js))
            total+=coefficient*measure
        return total
    val=read(a,[2,5,-1])
    assert val==read(b,[2,5,5,-1])
    print('Clock: equal three-sample response before and after subdivision:',val)
if __name__=='__main__':
    grassmann()
    bar()
    cubes()
    clock()

