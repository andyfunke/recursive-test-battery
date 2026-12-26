"""From the specification, by key@revision:
R03.1-Ink cascade01-duplex:10042005000000000000@7e58090cd46bc542238bc03fed3dfd824667aa938c27c5205beb075144fca78d
R04.1-Ink cascade01-duplex:10042006000000000000@5270f49162c230e1a22eee55d11b97808b52b6854ed2a2b3bb92358d0e578527
"""
import unittest
import importlib
import ink


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Ink(unittest.TestCase):

    def test_01(self):
        """R03.1-Ink, R04.1-Ink: ink(0,)"""
        self.assertEqual(seen(ink.ink, (0,)), ('int', 0))

    def test_02(self):
        """R03.1-Ink: ink(-1,)"""
        self.assertEqual(seen(ink.ink, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R03.1-Ink, R04.1-Ink: ink(1,)"""
        self.assertEqual(seen(ink.ink, (1,)), ('int', 7))

    def test_04(self):
        """R03.1-Ink, R04.1-Ink: ink(2,)"""
        self.assertEqual(seen(ink.ink, (2,)), ('int', 14))

    def test_05(self):
        """R03.1-Ink, R04.1-Ink: ink(250,)"""
        self.assertEqual(seen(ink.ink, (250,)), ('int', 1750))

    def test_06(self):
        """R03.1-Ink: ink(251,)"""
        self.assertEqual(seen(ink.ink, (251,), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R03.1-Ink: ink('',)"""
        self.assertEqual(seen(ink.ink, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R03.1-Ink: ink('1',)"""
        self.assertEqual(seen(ink.ink, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R03.1-Ink: ink(1.0,)"""
        self.assertEqual(seen(ink.ink, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R03.1-Ink: ink(1.5,)"""
        self.assertEqual(seen(ink.ink, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R03.1-Ink: ink(False,)"""
        self.assertEqual(seen(ink.ink, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Ink: ink(None,)"""
        self.assertEqual(seen(ink.ink, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R03.1-Ink: ink([125],)"""
        self.assertEqual(seen(ink.ink, ([125],), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R03.1-Ink: ink([],)"""
        self.assertEqual(seen(ink.ink, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R03.1-Ink: ink(b'5',)"""
        self.assertEqual(seen(ink.ink, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R03.1-Ink: ink({'a': 125},)"""
        self.assertEqual(seen(ink.ink, ({'a': 125},), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R03.1-Ink, R04.1-Ink: ink(250,) then (-1,) then (0,) then (250,)"""
        self.assertEqual(seen(ink.ink, (250,)), ('int', 1750))
        self.assertEqual(seen(ink.ink, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(ink.ink, (0,)), ('int', 0))
        self.assertEqual(seen(ink.ink, (250,)), ('int', 1750))
