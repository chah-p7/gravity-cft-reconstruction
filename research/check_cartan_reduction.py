"""Exact checks of torsion, ghosts and corner modes. Requires SymPy."""
import sympy as s


def torsion(k):
    # K columns K_i; oriented dual 2-forms indexed by (j,k).
    e = s.eye(3)
    return s.Matrix.hstack(*(k[:,(i+1)%3].cross(e[:,(i+2)%3])
                           -k[:,(i+2)%3].cross(e[:,(i+1)%3]) for i in range(3)))


def test():
    k = s.Matrix(3,3,s.symbols('k:9'))
    y = torsion(k)
    assert y == s.trace(k)*s.eye(3)-k.T
    assert k == s.trace(y)/2*s.eye(3)-y.T
    op = y.reshape(9,1).jacobian(list(k))
    assert op.det()==-2 and op.rank()==9
    # Linearized gauge parameter change (lambda,xi) -> (lambda+w xi,e xi).
    w = s.Matrix(3,3,s.symbols('w:9'))
    J = s.eye(3).row_join(w).col_join(s.zeros(3).row_join(k))
    assert J.det() == k.det()
    # Fourier basis alpha_m=cos(m theta) X, beta_n=sin(n theta) Y, B(X,Y)=1.
    t = s.Symbol('t', real=True)
    for m in range(1,5):
        for n in range(1,5):
            entry = s.integrate(s.cos(m*t)*s.diff(s.sin(n*t),t),(t,0,2*s.pi))
            assert entry == (s.pi*n if n==m else 0)
    # Relative cochains of an interval, with both endpoints fixed.
    d = s.Matrix([[-1,1]])
    assert 2-d.rank()==1 and 1-d.rank()==0
    assert d[:,[]].rank()==0 and 1-d[:,[]].rank()==1
    print("torsion rank 9, determinant -2; ghost Jacobian; 16 charge integrals; relative interval passed")


if __name__ == "__main__":
    test()
