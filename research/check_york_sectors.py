"""Check the orbit formulas and truncation, using mpmath only.
The diagnostic trace uses the first orbit, not a numerical spectral trace.
"""
import mpmath as m
m.mp.dps = 80
L = 2*m.acosh(m.mpf(3)/2)
A = L**2/4
s3 = m.sqrt(3)/2

def coeff(s, n):
    # A(x)=sqrt(x)/sinh(sqrt(x)); B_s(x)=s*atan(sinh(sqrt(x))/s)/sqrt(x)
    a, b = [], []
    for j in range(n):
        a.append(m.mpf(j==0)-sum(a[j-i]/m.factorial(2*i+1) for i in range(1,j+1)))
        c = 1/m.factorial(2*j)
        c -= sum((2*(j-i)+1)*b[j-i]*2**(2*i-1)/(s*s*m.factorial(2*i))
                 for i in range(1,j+1))
        b.append(c/(2*j+1))
    return a,b

def integral(f,t):
    return m.quad(lambda v: m.exp(-v*v)*f(m.sqrt(t)*v), [0,1,3,6,10,15])/m.sqrt(m.pi)

def check(t):
    n = int(1/t)
    a,b = coeff(s3,n)
    _,c = coeff(m.mpf(1),n)
    # k=1: order-two coefficient -1, sum of order-three coefficients -1
    exact = integral(lambda x: x/m.sinh(x),t)/(6*t)
    for s,order in [(s3,3),(m.mpf(1),2)]:
        exact -= integral(lambda x: s*x*m.atan(m.sinh(x)/s),t)/(order*s*s*t)
    trunc = sum(t**j*(m.rf(m.mpf('.5'),j)*a[j]/(12*t)
                      -m.rf(m.mpf('1.5'),j)*(b[j]/9+c[j]/8)) for j in range(n))
    first = L/m.sqrt(5)*m.exp(-A/t)/m.sqrt(4*m.pi*t)
    ratio = abs(exact-trunc)/first
    print("t, N, zero-sector error/first orbit:",t,n,m.nstr(ratio,10))
    _,b2=coeff(m.mpf(1),2*n)
    exact2 = -integral(lambda x: x*m.atan(m.sinh(x)),t)/t
    trunc2 = -sum(m.rf(m.mpf('1.5'),j)*b2[j]*t**j/4 for j in range(2*n))
    L4=2*m.acosh(2)
    second = 2*L4/m.sqrt(12)*m.exp(-L4**2/(4*t))/m.sqrt(4*m.pi*t)
    ratio2=abs(exact2-trunc2)/second
    print("order-two elliptic truncation error/second orbit:",m.nstr(ratio2,10))
    return ratio,ratio2

def check_orbit():
    t = m.mpf('.4')
    # In Fermi coordinates, integrate the off-axis Jacobian at fixed heat variable u.
    s = m.sinh(L/2)
    for u in [L+m.mpf('.1'),L+1]:
        z = m.sqrt((m.cosh(u)-m.cosh(L))/(2*s*s))
        v = m.quad(lambda x: z/m.sqrt(m.cosh(u)-m.cosh(L)-2*s*s*z*z*x*x),[-1,0,1])
        assert abs(v-m.pi/(m.sqrt(2)*s)) < m.mpf('1e-23')
    for beta in [m.mpf('.25'),m.mpf(2)]:
        value = beta/(4*m.pi)*m.quad(lambda v: m.exp(-(beta**2+L**2)/(4*v)-v/4)/v**2,[0,1,10,m.inf])
        z=m.sqrt(beta**2+L**2)
        assert abs(value-beta*m.besselk(1,z/2)/(2*m.pi*z)) < m.mpf('1e-40')

if __name__ == "__main__":
    check_orbit()
    vals=[check(1/m.mpf(n)) for n in [10,20,40,60]]
    assert all(a[i]>b[i] for a,b in zip(vals,vals[1:]) for i in (0,1))
