"""Finite checks for A_infty_II_Observable_Quotient_zh.md (stdlib only)."""
import unittest
from collections import Counter
from itertools import product


def differential(mask, gaps):
    for i in range(gaps):
        bit = 1 << i
        if not mask & bit:
            yield mask | bit, (-1) ** bin(mask & (bit - 1)).count("1")


def contraction(mask, gaps):
    if mask & 1:
        yield mask ^ 1, 1


def compose(left, right, mask, gaps):
    result = Counter()
    for mid, a in right(mask, gaps):
        for out, b in left(mid, gaps):
            result[out] += a * b
    return result


class QuotientTests(unittest.TestCase):
    def test_ideal(self):
        # Paths multiply left to right. Unlisted products are zero.
        mul = {"ee": "e", "ff": "f", "eu": "u", "uf": "u",
               "fv": "v", "ve": "v", "11": "1", "1x": "x", "x1": "x"}
        for ideal, defect in [("euv", set()), ("e", set()), ("x", {"x"})]:
            square = {mul[a+b] for a, b in product(ideal, repeat=2) if a+b in mul}
            self.assertEqual(set(ideal) - square, defect)
            self.assertLessEqual(square, set(ideal))

    def test_return_paths(self):
        arrows = {"u": ("e", "f"), "v": ("f", "e")}
        for n in range(11):
            paths = []
            for word in product(arrows, repeat=n):
                vertices = ["f"]
                for a in word:
                    src, dst = arrows[a]
                    if vertices[-1] != src:
                        break
                    vertices.append(dst)
                else:
                    if vertices[-1] == "f":
                        paths.append(vertices)
            self.assertEqual(len(paths), int(n % 2 == 0))
            for path in paths:
                cuts = [i for i, vertex in enumerate(path) if vertex == "f"]
                self.assertEqual(cuts, list(range(0, n+1, 2)))
                for d in (0, 1):
                    self.assertEqual(sum(-d-1 for _ in path[1:]),
                                     -(n//2)*(2*d+2))

    def test_cobar(self):
        for weight in range(1, 10):
            gaps = weight - 1
            for mask in range(1 << gaps):
                dd = compose(differential, differential, mask, gaps)
                self.assertFalse(any(dd.values()))
                total = compose(differential, contraction, mask, gaps)
                total.update(compose(contraction, differential, mask, gaps))
                self.assertEqual({i: v for i, v in total.items() if v},
                                 {mask: 1} if gaps else {})

    def test_simplicial_boundary(self):
        # Compute d_i s_j via ordered maps [n] -> [n+1] -> [n].
        # A map missing a vertex kills a cycle.
        for n in range(1, 13):
            def face(i, j):
                image = [t - int(t > j) for t in range(n+2) if t != i]
                return int(image == list(range(n+1)))
            faces = [face(i, 0)*(face(i, 0)-face(i, 1)) for i in range(n+2)]
            self.assertEqual(faces, [1]+[0]*(n+1))


if __name__ == "__main__":
    unittest.main(verbosity=2)
