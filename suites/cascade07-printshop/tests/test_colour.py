"""From the specification, by key@revision:
R03.1-Colour cascade07-printshop:10042005000000000000@6e39e6bffd26a3eb13f8989e01c9ed03f7f3da919f445a7fac444d39712878a5
R04.1-Colour cascade07-printshop:10042006000000000000@a00314179b66d86369b97129f559215b0c600e8bbeea1a3db65e23c4aad79e26
"""
import unittest
import importlib
import colour


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Colour(unittest.TestCase):

    def test_01(self):
        """R03.1-Colour, R04.1-Colour: colour(0,)"""
        self.assertEqual(seen(colour.colour, (0,)), ('int', 0))

    def test_02(self):
        """R03.1-Colour: colour(-1,)"""
        self.assertEqual(seen(colour.colour, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R03.1-Colour, R04.1-Colour: colour(1,)"""
        self.assertEqual(seen(colour.colour, (1,)), ('int', 30))

    def test_04(self):
        """R03.1-Colour, R04.1-Colour: colour(2,)"""
        self.assertEqual(seen(colour.colour, (2,)), ('int', 60))

    def test_05(self):
        """R03.1-Colour, R04.1-Colour: colour(200,)"""
        self.assertEqual(seen(colour.colour, (200,)), ('int', 6000))

    def test_06(self):
        """R03.1-Colour: colour(201,)"""
        self.assertEqual(seen(colour.colour, (201,), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R03.1-Colour: colour('',)"""
        self.assertEqual(seen(colour.colour, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R03.1-Colour: colour('1',)"""
        self.assertEqual(seen(colour.colour, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R03.1-Colour: colour(1.0,)"""
        self.assertEqual(seen(colour.colour, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R03.1-Colour: colour(1.5,)"""
        self.assertEqual(seen(colour.colour, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R03.1-Colour: colour(False,)"""
        self.assertEqual(seen(colour.colour, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R03.1-Colour: colour(None,)"""
        self.assertEqual(seen(colour.colour, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R03.1-Colour: colour([100],)"""
        self.assertEqual(seen(colour.colour, ([100],), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R03.1-Colour: colour([],)"""
        self.assertEqual(seen(colour.colour, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R03.1-Colour: colour(b'5',)"""
        self.assertEqual(seen(colour.colour, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R03.1-Colour: colour({'a': 100},)"""
        self.assertEqual(seen(colour.colour, ({'a': 100},), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R03.1-Colour, R04.1-Colour: colour(200,) then (-1,) then (0,) then (200,)"""
        self.assertEqual(seen(colour.colour, (200,)), ('int', 6000))
        self.assertEqual(seen(colour.colour, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(colour.colour, (0,)), ('int', 0))
        self.assertEqual(seen(colour.colour, (200,)), ('int', 6000))
