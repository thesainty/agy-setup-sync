import os
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import window_tools as w  # noqa: E402


def art(seed=1, wid=384, hei=216):
    """blocks of a few art pixels, like a painted picture"""
    r = np.random.RandomState(seed)
    a = np.zeros((hei, wid, 3), "u1") + 120
    for _ in range(900):
        y, x = r.randint(0, hei), r.randint(0, wid)
        a[y:y + r.randint(1, 9), x:x + r.randint(1, 9)] = r.randint(30, 225, 3)
    return a


class WindowTools(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def p(self, n):
        return os.path.join(self.d, n)

    def save(self, n, a, size=None):
        im = Image.fromarray(a)
        (im.resize(size, 0) if size else im).save(self.p(n))
        return self.p(n)

    def test_right_grid_is_found_and_comes_back_exactly(self):
        a = art()
        f = self.save("a.png", a, (2720, 1530))
        self.assertEqual(w.main(["grid", f]), 0)
        g, c = w.to_grid(w.rgb(f))
        self.assertTrue((g == a).all())
        self.assertLess((c > .07).mean(), .01)

    def test_other_grids_are_refused(self):
        for n in (256, 512):
            f = self.save(f"b{n}.png", art(2, n, n * 9 // 16), (2720, 1530))
            self.assertEqual(w.main(["grid", f]), 1)

    def test_take_only_in_the_mask_and_cut_things_are_reported(self):
        scene = np.zeros((300, 500, 3), "u1") + 150
        scene[:, ::7] = 120
        scene[::9] = 100
        s = self.save("s.png", scene)
        ans = scene[20:236, 40:424].copy()
        ans[60:100, 100:140] = (200, 60, 40)          # the painted thing
        f = self.save("ans.png", ans, (2720, 1530))
        m = np.zeros((300, 500), "u1")
        m[70:150, 130:200] = 255
        self.assertEqual(w.main(["take", "--scene", s, "--at", "40,20", "--answer", f, "--mask", self.save("m.png", m), "--out", self.p("o.png"), "--layer", self.p("l.png")]), 0)
        o = w.rgb(self.p("o.png"))
        self.assertTrue((o[80:120, 140:180] == (200, 60, 40)).all())
        same = np.ones((300, 500), bool)
        same[80:120, 140:180] = False
        self.assertTrue((o[same] == scene[same]).all())
        self.assertEqual((np.asarray(Image.open(self.p("l.png")))[..., 3] > 0).sum(), 1600)
        m[:90] = 0                                     # ten rows too low
        self.assertEqual(w.main(["take", "--scene", s, "--at", "40,20", "--answer", f, "--mask", self.save("m2.png", m), "--out", self.p("o2.png")]), 1)

    def test_card_and_beside(self):
        s = self.save("s.png", art(3, 500, 300))
        self.assertEqual(w.main(["card", "--picture", s, "--at", "50,40", "--out", self.p("c.png")]), 0)
        self.assertEqual(Image.open(self.p("c.png")).size, (2688, 1512))
        z = np.zeros((64, 64, 4), "u1")
        z[4:61, 20:44] = 255
        self.assertEqual(w.main(["beside", "--picture", s, "--figure", self.save("f.png", z), "--at", "200,200", "--out", self.p("b.png")]), 0)


if __name__ == "__main__":
    unittest.main()
