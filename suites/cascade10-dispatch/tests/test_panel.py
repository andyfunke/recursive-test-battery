"""From the specification, by key@revision:
R21.1-Panel cascade10-dispatch:10042017000000000000@90b1b0fa8d90fac7d4e71fd326e1168790b311bb55338ef180d01297b36f87cf
R22.1-Panel cascade10-dispatch:10042018000000000000@f1f4058626c298918c27731adea7165828c1b168fcab6d7ff0445c5525df8386
R23.1-Panel cascade10-dispatch:10042019000000000000@72f9af46b82f4e423e2a960821719fb705f04405ad32337400fa567ce935cc5d
"""
import unittest
import importlib
import panel


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Panel(unittest.TestCase):

    def test_01(self):
        """R21.1-Panel, R22.1-Panel, R23.1-Panel: pixels(0, 10)"""
        self.assertEqual(seen(panel.pixels, (0, 10)), ('int', 0))

    def test_02(self):
        """R22.1-Panel: pixels(1, 9)"""
        self.assertEqual(seen(panel.pixels, (1, 9), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R21.1-Panel: pixels(-1, 10)"""
        self.assertEqual(seen(panel.pixels, (-1, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R21.1-Panel, R22.1-Panel, R23.1-Panel: pixels(3, 10)"""
        self.assertEqual(seen(panel.pixels, (3, 10)), ('int', 30))

    def test_05(self):
        """R21.1-Panel, R23.1-Panel: pixels(6, 10)"""
        self.assertEqual(seen(panel.pixels, (6, 10)), ('int', 60))

    def test_06(self):
        """R21.1-Panel: pixels(7, 10)"""
        self.assertEqual(seen(panel.pixels, (7, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R21.1-Panel, R22.1-Panel, R23.1-Panel: pixels(1, 20)"""
        self.assertEqual(seen(panel.pixels, (1, 20)), ('int', 20))

    def test_08(self):
        """R22.1-Panel: pixels(1, 21)"""
        self.assertEqual(seen(panel.pixels, (1, 21), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R21.1-Panel, R22.1-Panel, R23.1-Panel: pixels(3, 20)"""
        self.assertEqual(seen(panel.pixels, (3, 20)), ('int', 60))

    def test_10(self):
        """R22.1-Panel: pixels(0, '')"""
        self.assertEqual(seen(panel.pixels, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R22.1-Panel: pixels(0, '1')"""
        self.assertEqual(seen(panel.pixels, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R22.1-Panel: pixels(0, 10.0)"""
        self.assertEqual(seen(panel.pixels, (0, 10.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R22.1-Panel: pixels(0, 10.5)"""
        self.assertEqual(seen(panel.pixels, (0, 10.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R22.1-Panel: pixels(0, None)"""
        self.assertEqual(seen(panel.pixels, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R22.1-Panel: pixels(0, [10])"""
        self.assertEqual(seen(panel.pixels, (0, [10]), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R22.1-Panel: pixels(0, [])"""
        self.assertEqual(seen(panel.pixels, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R22.1-Panel: pixels(0, b'5')"""
        self.assertEqual(seen(panel.pixels, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R22.1-Panel: pixels(0, {'a': 10})"""
        self.assertEqual(seen(panel.pixels, (0, {'a': 10}), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R21.1-Panel: pixels('', 10)"""
        self.assertEqual(seen(panel.pixels, ('', 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R21.1-Panel: pixels('1', 10)"""
        self.assertEqual(seen(panel.pixels, ('1', 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R21.1-Panel: pixels(1.0, 10)"""
        self.assertEqual(seen(panel.pixels, (1.0, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R21.1-Panel: pixels(1.5, 10)"""
        self.assertEqual(seen(panel.pixels, (1.5, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R21.1-Panel: pixels(False, 10)"""
        self.assertEqual(seen(panel.pixels, (False, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R21.1-Panel: pixels(None, 10)"""
        self.assertEqual(seen(panel.pixels, (None, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R21.1-Panel: pixels([10], 10)"""
        self.assertEqual(seen(panel.pixels, ([10], 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R21.1-Panel: pixels([], 10)"""
        self.assertEqual(seen(panel.pixels, ([], 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R21.1-Panel: pixels(b'5', 10)"""
        self.assertEqual(seen(panel.pixels, (b'5', 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R21.1-Panel: pixels({'a': 10}, 10)"""
        self.assertEqual(seen(panel.pixels, ({'a': 10}, 10), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R21.1-Panel, R22.1-Panel, R23.1-Panel: pixels(6, 10) then (1, 9) then (0, 10) then (6, 10)"""
        self.assertEqual(seen(panel.pixels, (6, 10)), ('int', 60))
        self.assertEqual(seen(panel.pixels, (1, 9), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(panel.pixels, (0, 10)), ('int', 0))
        self.assertEqual(seen(panel.pixels, (6, 10)), ('int', 60))
