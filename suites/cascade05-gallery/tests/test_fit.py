"""From the specification, by key@revision:
R01.1-Fit cascade05-gallery:10042003000000000000@c18fdd4438e920ac6f98e58950d1388facfb176739d5e741b1fc8a281bb30e14
R02.1-Fit cascade05-gallery:10042004000000000000@d72bb37e7641af5e9439fe45de20acb1c35a95fbbb90c3ed89a168d76d802069
"""
import unittest
import importlib
import fit


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Fit(unittest.TestCase):

    def test_01(self):
        """R01.1-Fit: fit(0,)"""
        self.assertEqual(seen(fit.fit, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R01.1-Fit: fit(1,)"""
        self.assertEqual(seen(fit.fit, (1,)), ('int', 1))

    def test_03(self):
        """R01.1-Fit, R02.1-Fit: fit(159,)"""
        self.assertEqual(seen(fit.fit, (159,)), ('int', 159))

    def test_04(self):
        """R01.1-Fit, R02.1-Fit: fit(160,)"""
        self.assertEqual(seen(fit.fit, (160,)), ('int', 160))

    def test_05(self):
        """R01.1-Fit, R02.1-Fit: fit(200,)"""
        self.assertEqual(seen(fit.fit, (200,)), ('int', 160))

    def test_06(self):
        """R01.1-Fit, R02.1-Fit: fit(4096,)"""
        self.assertEqual(seen(fit.fit, (4096,)), ('int', 160))

    def test_07(self):
        """R01.1-Fit: fit(4097,)"""
        self.assertEqual(seen(fit.fit, (4097,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Fit: fit('',)"""
        self.assertEqual(seen(fit.fit, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Fit: fit('1',)"""
        self.assertEqual(seen(fit.fit, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Fit: fit(1.0,)"""
        self.assertEqual(seen(fit.fit, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Fit: fit(1.5,)"""
        self.assertEqual(seen(fit.fit, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Fit: fit(None,)"""
        self.assertEqual(seen(fit.fit, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Fit: fit(True,)"""
        self.assertEqual(seen(fit.fit, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Fit: fit([159],)"""
        self.assertEqual(seen(fit.fit, ([159],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Fit: fit([],)"""
        self.assertEqual(seen(fit.fit, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Fit: fit(b'5',)"""
        self.assertEqual(seen(fit.fit, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Fit: fit({'a': 159},)"""
        self.assertEqual(seen(fit.fit, ({'a': 159},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Fit, R02.1-Fit: fit(4096,) then (0,) then (1,) then (4096,)"""
        self.assertEqual(seen(fit.fit, (4096,)), ('int', 160))
        self.assertEqual(seen(fit.fit, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(fit.fit, (1,)), ('int', 1))
        self.assertEqual(seen(fit.fit, (4096,)), ('int', 160))
