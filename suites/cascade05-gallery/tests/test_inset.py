"""From the specification, by key@revision:
R03.1-Inset cascade05-gallery:10042005000000000000@46db4cf9240f4d6f15ae0f3ac3dfb889f64213d71441ea90ca630607f309e7fb
R04.1-Inset cascade05-gallery:10042006000000000000@79cb1df603fc93f5ac2143ed1fa685fcd654ab30b64d5a63d0990991d3b70f16
"""
import unittest
import importlib
import inset


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Inset(unittest.TestCase):

    def test_01(self):
        """R03.1-Inset: inset(0,)"""
        self.assertEqual(seen(inset.inset, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R03.1-Inset, R04.1-Inset: inset(1,)"""
        self.assertEqual(seen(inset.inset, (1,)), ('int', 79))

    def test_03(self):
        """R03.1-Inset, R04.1-Inset: inset(98,)"""
        self.assertEqual(seen(inset.inset, (98,)), ('int', 31))

    def test_04(self):
        """R03.1-Inset, R04.1-Inset: inset(99,)"""
        self.assertEqual(seen(inset.inset, (99,)), ('int', 30))

    def test_05(self):
        """R03.1-Inset, R04.1-Inset: inset(100,)"""
        self.assertEqual(seen(inset.inset, (100,)), ('int', 30))

    def test_06(self):
        """R03.1-Inset, R04.1-Inset: inset(160,)"""
        self.assertEqual(seen(inset.inset, (160,)), ('int', 0))

    def test_07(self):
        """R03.1-Inset: inset(161,)"""
        self.assertEqual(seen(inset.inset, (161,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R03.1-Inset: inset('',)"""
        self.assertEqual(seen(inset.inset, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R03.1-Inset: inset('1',)"""
        self.assertEqual(seen(inset.inset, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R03.1-Inset: inset(1.0,)"""
        self.assertEqual(seen(inset.inset, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R03.1-Inset: inset(1.5,)"""
        self.assertEqual(seen(inset.inset, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Inset: inset(None,)"""
        self.assertEqual(seen(inset.inset, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R03.1-Inset: inset(True,)"""
        self.assertEqual(seen(inset.inset, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R03.1-Inset: inset([159],)"""
        self.assertEqual(seen(inset.inset, ([159],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R03.1-Inset: inset([],)"""
        self.assertEqual(seen(inset.inset, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R03.1-Inset: inset(b'5',)"""
        self.assertEqual(seen(inset.inset, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R03.1-Inset: inset({'a': 159},)"""
        self.assertEqual(seen(inset.inset, ({'a': 159},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R03.1-Inset, R04.1-Inset: inset(1,) then (0,) then (98,) then (1,)"""
        self.assertEqual(seen(inset.inset, (1,)), ('int', 79))
        self.assertEqual(seen(inset.inset, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(inset.inset, (98,)), ('int', 31))
        self.assertEqual(seen(inset.inset, (1,)), ('int', 79))
