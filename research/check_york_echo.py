"""SciPy checks for a single image, plus exact shortest-label enumeration."""
from math import pi,sinh,cosh,sqrt,exp,asinh,acosh
from itertools import product
from scipy.integrate import quad
from scipy.special import j1

d=2*asinh(.25)
def heat(t):
    def f(v):
        u=d+v*v
        return 2*v*u*exp(-u*u/(4*t))/sqrt(2*sinh(d+v*v/2)*sinh(v*v/2))
    return sqrt(2)*exp(-t/4)/(4*pi*t)**1.5*quad(f,0,3,epsabs=1e-14)[0]

def sh(v):
    return 1/(4*pi*sqrt(sinh(d+v*v/2)*sinh(v*v/2)))

def response(v):
    s=d+v*v
    def f(w):
        u=d+w*w
        x=sqrt(max(0,(v-w)*(v+w)*(s+u)))
        return w*u*sh(w)*(j1(x/2)/x if x else .25)
    return sh(v)-quad(f,0,v,epsabs=1e-13)[0]

def from_wave(t):
    def f(v):
        s=d+v*v
        return 2*v*s*exp(-s*s/(4*t))*response(v)
    return quad(f,0,2,epsabs=1e-14)[0]/(2*sqrt(pi)*t**1.5)

hits=[]
for a,b,c,e in product(range(-5,6),repeat=4):
    if a*e-b*c!=1 or (a,b,c,e)<(0,0,0,0):
        continue
    z=(2j*a+b)/(2j*c+e)
    r=acosh(1+abs(z-2j)**2/(4*z.imag))
    if r>0: hits.append(r)
hits.sort()
assert abs(hits[0]-d)<1e-12 and hits[:2]==[hits[0]]*2
assert abs(hits[2]-2*asinh(.5))<1e-12
for t in (.04,.02,.01,.005):
    x=heat(t)
    assert abs(from_wave(t)/x-1)<1e-8
    print(t,"two shortest images",2*x,"ratio to asymptotic",4*pi*t*x*sqrt(sinh(d)/d)*exp(d*d/(4*t)))
v=.001
assert abs(2*v*response(v)*sqrt(2)*pi*sqrt(sinh(d))-1)<1e-5
print("York time ratio",exp(d))
