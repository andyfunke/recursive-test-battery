"""From the specification, by key@revision:
R05.1-Subtotal cascade07-printshop:10042007000000000000@070850e61aee5264a064a5392b6da5d5e8d49bf047263e5860df02f0454b7dc3
R06.1-Subtotal cascade07-printshop:10042008000000000000@7681c6492a187ac94e26135d36830ba696b8ab3153e2573529c1673cd0e3fdf5
R07.1-Subtotal cascade07-printshop:10042009000000000000@8a6f13d03c829dcaac043a1059ee136666d783ea9de7a5911dab8b8b37a32b5b
"""
import unittest
import importlib
import subtotal


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Subtotal(unittest.TestCase):

    def test_01(self):
        """R05.1-Subtotal, R06.1-Subtotal, R07.1-Subtotal: combine(0, 0)"""
        self.assertEqual(seen(subtotal.combine, (0, 0)), ('int', 0))

    def test_02(self):
        """R05.1-Subtotal: combine(-1, 0)"""
        self.assertEqual(seen(subtotal.combine, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R06.1-Subtotal: combine(0, -1)"""
        self.assertEqual(seen(subtotal.combine, (0, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R05.1-Subtotal, R07.1-Subtotal: combine(0, 38)"""
        self.assertEqual(seen(subtotal.combine, (0, 38)), ('int', 38))

    def test_05(self):
        """R05.1-Subtotal, R06.1-Subtotal, R07.1-Subtotal: combine(8, 30)"""
        self.assertEqual(seen(subtotal.combine, (8, 30)), ('int', 38))

    def test_06(self):
        """R05.1-Subtotal, R06.1-Subtotal, R07.1-Subtotal: combine(8, 60)"""
        self.assertEqual(seen(subtotal.combine, (8, 60)), ('int', 68))

    def test_07(self):
        """R05.1-Subtotal, R06.1-Subtotal, R07.1-Subtotal: combine(800, 0)"""
        self.assertEqual(seen(subtotal.combine, (800, 0)), ('int', 800))

    def test_08(self):
        """R05.1-Subtotal: combine(801, 0)"""
        self.assertEqual(seen(subtotal.combine, (801, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R05.1-Subtotal, R06.1-Subtotal, R07.1-Subtotal: combine(0, 6000)"""
        self.assertEqual(seen(subtotal.combine, (0, 6000)), ('int', 6000))

    def test_10(self):
        """R06.1-Subtotal: combine(0, 6001)"""
        self.assertEqual(seen(subtotal.combine, (0, 6001), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R05.1-Subtotal: combine('', 0)"""
        self.assertEqual(seen(subtotal.combine, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R05.1-Subtotal: combine('1', 0)"""
        self.assertEqual(seen(subtotal.combine, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R06.1-Subtotal: combine(0, '')"""
        self.assertEqual(seen(subtotal.combine, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R06.1-Subtotal: combine(0, '1')"""
        self.assertEqual(seen(subtotal.combine, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R06.1-Subtotal: combine(0, 1.0)"""
        self.assertEqual(seen(subtotal.combine, (0, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R06.1-Subtotal: combine(0, 1.5)"""
        self.assertEqual(seen(subtotal.combine, (0, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R06.1-Subtotal: combine(0, False)"""
        self.assertEqual(seen(subtotal.combine, (0, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R06.1-Subtotal: combine(0, None)"""
        self.assertEqual(seen(subtotal.combine, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R06.1-Subtotal: combine(0, [1])"""
        self.assertEqual(seen(subtotal.combine, (0, [1]), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R06.1-Subtotal: combine(0, [])"""
        self.assertEqual(seen(subtotal.combine, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R06.1-Subtotal: combine(0, b'5')"""
        self.assertEqual(seen(subtotal.combine, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R06.1-Subtotal: combine(0, {'a': 1})"""
        self.assertEqual(seen(subtotal.combine, (0, {'a': 1}), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R05.1-Subtotal: combine(1.0, 0)"""
        self.assertEqual(seen(subtotal.combine, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R05.1-Subtotal: combine(1.5, 0)"""
        self.assertEqual(seen(subtotal.combine, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R05.1-Subtotal: combine(False, 0)"""
        self.assertEqual(seen(subtotal.combine, (False, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R05.1-Subtotal: combine(None, 0)"""
        self.assertEqual(seen(subtotal.combine, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R05.1-Subtotal: combine([1], 0)"""
        self.assertEqual(seen(subtotal.combine, ([1], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R05.1-Subtotal: combine([], 0)"""
        self.assertEqual(seen(subtotal.combine, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R05.1-Subtotal: combine(b'5', 0)"""
        self.assertEqual(seen(subtotal.combine, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R05.1-Subtotal: combine({'a': 1}, 0)"""
        self.assertEqual(seen(subtotal.combine, ({'a': 1}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R05.1-Subtotal, R06.1-Subtotal, R07.1-Subtotal: combine(0, 6000) then (-1, 0) then (0, 0) then (0, 6000)"""
        self.assertEqual(seen(subtotal.combine, (0, 6000)), ('int', 6000))
        self.assertEqual(seen(subtotal.combine, (-1, 0), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(subtotal.combine, (0, 0)), ('int', 0))
        self.assertEqual(seen(subtotal.combine, (0, 6000)), ('int', 6000))
