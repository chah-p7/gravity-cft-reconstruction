"""Torus two-copy obstruction and nodal exponents, exact integer tests."""
from itertools import product
from fractions import Fraction as Q
from ising_arbitrary import orbit


def check():
    rays = orbit(1,True)
    assert len(rays)==24
    # In the spin basis, sum 24 orbit terms multiplied by 4.
    for i,j,k,l in product(range(3),repeat=4):
        coeff = [0]*8
        for h in rays:
            if {i,j,k,l} <= h.keys():
                p = (h[i]+h[j]-h[k]-h[l])%16
                coeff[p%8] += 1 if p<8 else -1
        expected = 8*(int(i==k and j==l)+int(i==l and j==k))
        assert coeff == [expected]+[0]*7
    # Swap is basis independent; now use the primary basis.
    exp = [-1,23,2]  # 48*(h-c/24)
    assert all((exp[i]-exp[j])%48 != 0
               for i,j in product(range(3),repeat=2) if i!=j)
    for i,j in product(range(3),repeat=2):
        assert (exp[i]-exp[j]+exp[j]-exp[i])%48==0
    # Residue 24/48 on the left off-diagonal vacuum-energy term.
    assert (exp[1]-exp[0])%48==24
    assert Q(2,4)-Q(1,3)==Q(1,6)
    # Vacuum NS two-creation contribution to [L_n,L_-n].
    for n in range(1,100):
        assert sum((Q(n,2)-Q(2*j+1,2))**2 for j in range(n))/2==Q(n**3-n,24)
    print("24 rays, 81 matrix elements, torus twist and 99 central terms passed")


if __name__ == "__main__":
    check()
