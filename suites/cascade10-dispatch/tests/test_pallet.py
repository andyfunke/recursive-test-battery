"""From the specification, by key@revision:
R17.1-Pallet cascade10-dispatch:10042013000000000000@38bdb8d0d9a9129dae41cec00577703a730f06f01fefd7f37e227c420bd9f987
R18.1-Pallet cascade10-dispatch:10042014000000000000@e024d7a89701a603f01843778f35dab4d9cce423ec20a963a4efa7dc14c4b2d6
"""
import unittest
import importlib
import pallet


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Pallet(unittest.TestCase):

    def test_01(self):
        """R17.1-Pallet, R18.1-Pallet: places(0,)"""
        self.assertEqual(seen(pallet.places, (0,)), ('int', 0))

    def test_02(self):
        """R17.1-Pallet: places(-1,)"""
        self.assertEqual(seen(pallet.places, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R17.1-Pallet, R18.1-Pallet: places(4,)"""
        self.assertEqual(seen(pallet.places, (4,)), ('int', 1))

    def test_04(self):
        """R17.1-Pallet, R18.1-Pallet: places(5,)"""
        self.assertEqual(seen(pallet.places, (5,)), ('int', 2))

    def test_05(self):
        """R17.1-Pallet, R18.1-Pallet: places(8,)"""
        self.assertEqual(seen(pallet.places, (8,)), ('int', 2))

    def test_06(self):
        """R17.1-Pallet, R18.1-Pallet: places(24,)"""
        self.assertEqual(seen(pallet.places, (24,)), ('int', 6))

    def test_07(self):
        """R17.1-Pallet: places(25,)"""
        self.assertEqual(seen(pallet.places, (25,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R17.1-Pallet: places('',)"""
        self.assertEqual(seen(pallet.places, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R17.1-Pallet: places('1',)"""
        self.assertEqual(seen(pallet.places, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R17.1-Pallet: places(1.0,)"""
        self.assertEqual(seen(pallet.places, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R17.1-Pallet: places(1.5,)"""
        self.assertEqual(seen(pallet.places, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R17.1-Pallet: places(False,)"""
        self.assertEqual(seen(pallet.places, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R17.1-Pallet: places(None,)"""
        self.assertEqual(seen(pallet.places, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R17.1-Pallet: places([12],)"""
        self.assertEqual(seen(pallet.places, ([12],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R17.1-Pallet: places([],)"""
        self.assertEqual(seen(pallet.places, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R17.1-Pallet: places(b'5',)"""
        self.assertEqual(seen(pallet.places, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R17.1-Pallet: places({'a': 12},)"""
        self.assertEqual(seen(pallet.places, ({'a': 12},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R17.1-Pallet, R18.1-Pallet: places(24,) then (-1,) then (0,) then (24,)"""
        self.assertEqual(seen(pallet.places, (24,)), ('int', 6))
        self.assertEqual(seen(pallet.places, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(pallet.places, (0,)), ('int', 0))
        self.assertEqual(seen(pallet.places, (24,)), ('int', 6))
