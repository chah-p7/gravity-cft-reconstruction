"""Torus two-copy obstruction and nodal exponents, exact integer tests."""
from itertools import product
from fractions import Fraction as Q
from ising_arbitrary import orbit, step
from ising_wormhole import T, channel_phases


def twist(tensor, copies):
    """Conjugate the computed two-copy tensor by T in the selected slots.

    Entries are in Z[zeta_16], in the basis 1,...,zeta_16**7.
    """
    perm, phase = T
    result = {}
    for key, coeff in tensor.items():
        target = list(key)
        shift = 0
        for side in copies:
            i, k = key[side], key[side+2]
            target[side], target[side+2] = perm[i], perm[k]
            shift += phase[i]-phase[k]
        moved = [0]*8
        for power, value in enumerate(coeff):
            exponent = (power+shift) % 16
            moved[exponent % 8] = value if exponent < 8 else -value
        result[tuple(target)] = moved
    return result


def check():
    if not __debug__:
        raise SystemExit('Checks require assertions; omit -O.')
    rays = orbit(1,True)
    assert len(rays)==24
    # In the spin basis, sum 24 orbit terms multiplied by 4.
    tensor = {}
    for i,j,k,l in product(range(3),repeat=4):
        coeff = [0]*8
        for h in rays:
            if {i,j,k,l} <= h.keys():
                p = (h[i]+h[j]-h[k]-h[l])%16
                coeff[p%8] += 1 if p<8 else -1
        expected = 8*(int(i==k and j==l)+int(i==l and j==k))
        assert coeff == [expected]+[0]*7
        tensor[i, j, k, l] = coeff
    # Cross-check the RT generator against the independently implemented ray action.
    assert tuple(zip(*(step(q, ('T', 1), 1) for q in range(3)))) == T
    assert twist(tensor, (0, 1)) == tensor
    assert twist(tensor, (0,)) != tensor
    assert twist(tensor, (1,)) != tensor

    # Compare the cylinder exponents with both CFT weights and the RT generator.
    weights = (Q(0), Q(1, 2), Q(1, 16))
    central_charge = Q(1, 2)
    exp = [-1, 23, 2]
    assert exp == [48*(weight-central_charge/24) for weight in weights]
    relative = tuple((x-exp[0]) % 48 for x in exp)
    assert relative == tuple(3*x for x in channel_phases(T))
    assert len(set(relative)) == 3 and relative[1] == 24
    assert Q(2,4)-Q(1,3)==Q(1,6)
    # Vacuum NS two-creation contribution to [L_n,L_-n].
    for n in range(1,100):
        assert sum((Q(n,2)-Q(2*j+1,2))**2 for j in range(n))/2==Q(n**3-n,24)
    print("24 rays, 81 matrix elements, simultaneous vs single twists, cylinder exponents and 99 central terms passed")


if __name__ == "__main__":
    check()
