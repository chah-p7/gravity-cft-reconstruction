"""Exact checks for the scale elimination in Einstein_Scale_zh.md. SymPy only."""
import sympy as s

u,r,b,y,h = s.symbols('u r b y h', positive=True)
A = -3*b*r**2
S = A*u+b*u**3
w = (u-r)*s.sqrt(2*b*(u+2*r))
assert s.simplify(S+2*b*r**3-w**2/2)==0
assert s.simplify(s.diff(w,u).subs(u,r)**2-6*b*r)==0


def proj(n):
    if n%2:
        return s.Integer(0)
    return (-h)**(n//2)*s.factorial2(n-1)


def hom(n):
    if n==0:
        return s.Integer(0)
    if n==1:
        return s.Integer(1)
    return y**(n-1)-h*(n-1)*hom(n-2)


for n in range(41):
    f = hom(n)
    assert s.expand(h*f.diff(y)+y*f-y**n+proj(n))==0
    assert s.expand(hom(n+1)+(h*n*hom(n-1) if n else 0)-y**n)==0
    assert s.expand(proj(n+1)+(h*n*proj(n-1) if n else 0))==0

# Noncritical inverse to order h^6 with f = 1+u.
f = 1+u
z = s.Integer(1)
a = z/f
v = a
for i in range(1,7):
    a = s.factor(-a.diff(u)/f)
    v += h**i*a
assert s.simplify(f*v+h*v.diff(u)-z-h**7*a.diff(u))==0

# Matching one scale across two pieces is different from eliminating twice.
def critical_value(a,b):
    return s.simplify(-2*b*(-s.sympify(a)/(3*b))**s.Rational(3,2))

assert critical_value(-3,1)+critical_value(-12,1)==-18
assert s.simplify(critical_value(-15,2)+5*s.sqrt(10))==0
print('Scale normal form, 41 monomials, noncritical inverse and gluing test passed.')
