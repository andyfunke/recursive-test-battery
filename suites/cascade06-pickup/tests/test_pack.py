"""From the specification, by key@revision:
R01.1-Pack cascade06-pickup:10042003000000000000@13363335a3b1ef16a833ebccdf0ce2d7a1d1e3e4391cafea27db40a2670f99e4
R02.1-Pack cascade06-pickup:10042004000000000000@0b3f8bfa8b81d3ca6d979c93b6a69c3b044cd42f17fe9bf946a85578848b34b0
"""
import unittest
import importlib
import pack


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Pack(unittest.TestCase):

    def test_01(self):
        """R01.1-Pack: pieces(0,)"""
        self.assertEqual(seen(pack.pieces, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R01.1-Pack, R02.1-Pack: pieces(1,)"""
        self.assertEqual(seen(pack.pieces, (1,)), ('int', 6))

    def test_03(self):
        """R01.1-Pack, R02.1-Pack: pieces(2,)"""
        self.assertEqual(seen(pack.pieces, (2,)), ('int', 12))

    def test_04(self):
        """R01.1-Pack, R02.1-Pack: pieces(8,)"""
        self.assertEqual(seen(pack.pieces, (8,)), ('int', 48))

    def test_05(self):
        """R01.1-Pack: pieces(9,)"""
        self.assertEqual(seen(pack.pieces, (9,), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R01.1-Pack: pieces('',)"""
        self.assertEqual(seen(pack.pieces, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R01.1-Pack: pieces('1',)"""
        self.assertEqual(seen(pack.pieces, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Pack: pieces(1.0,)"""
        self.assertEqual(seen(pack.pieces, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Pack: pieces(1.5,)"""
        self.assertEqual(seen(pack.pieces, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Pack: pieces(None,)"""
        self.assertEqual(seen(pack.pieces, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Pack: pieces(True,)"""
        self.assertEqual(seen(pack.pieces, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Pack: pieces([1],)"""
        self.assertEqual(seen(pack.pieces, ([1],), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Pack: pieces([],)"""
        self.assertEqual(seen(pack.pieces, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Pack: pieces(b'5',)"""
        self.assertEqual(seen(pack.pieces, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Pack: pieces({'a': 1},)"""
        self.assertEqual(seen(pack.pieces, ({'a': 1},), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Pack, R02.1-Pack: pieces(8,) then (0,) then (1,) then (8,)"""
        self.assertEqual(seen(pack.pieces, (8,)), ('int', 48))
        self.assertEqual(seen(pack.pieces, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(pack.pieces, (1,)), ('int', 6))
        self.assertEqual(seen(pack.pieces, (8,)), ('int', 48))
