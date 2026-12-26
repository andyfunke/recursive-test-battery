"""From the specification, by key@revision:
R01.1-Volume cascade03-parcel:10042003000000000000@c4dda8a888a03a3285ec89c51bded13e4af20f2d601f8c90c7158d968ed94299
R02.1-Volume cascade03-parcel:10042004000000000000@7aa3058317df5938fd9229a0095ca2aca0cb752f17e98be6a37c93212e8833f8
"""
import unittest
import importlib
import volume


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Volume(unittest.TestCase):

    def test_01(self):
        """R01.1-Volume, R02.1-Volume: bulk(0,)"""
        self.assertEqual(seen(volume.bulk, (0,)), ('int', 0))

    def test_02(self):
        """R01.1-Volume: bulk(-1,)"""
        self.assertEqual(seen(volume.bulk, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R01.1-Volume, R02.1-Volume: bulk(5000,)"""
        self.assertEqual(seen(volume.bulk, (5000,)), ('int', 1))

    def test_04(self):
        """R01.1-Volume, R02.1-Volume: bulk(5001,)"""
        self.assertEqual(seen(volume.bulk, (5001,)), ('int', 2))

    def test_05(self):
        """R01.1-Volume, R02.1-Volume: bulk(8000,)"""
        self.assertEqual(seen(volume.bulk, (8000,)), ('int', 2))

    def test_06(self):
        """R01.1-Volume, R02.1-Volume: bulk(50000,)"""
        self.assertEqual(seen(volume.bulk, (50000,)), ('int', 10))

    def test_07(self):
        """R01.1-Volume: bulk(50001,)"""
        self.assertEqual(seen(volume.bulk, (50001,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Volume: bulk('',)"""
        self.assertEqual(seen(volume.bulk, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Volume: bulk('1',)"""
        self.assertEqual(seen(volume.bulk, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Volume: bulk(1.0,)"""
        self.assertEqual(seen(volume.bulk, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Volume: bulk(1.5,)"""
        self.assertEqual(seen(volume.bulk, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Volume: bulk(False,)"""
        self.assertEqual(seen(volume.bulk, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Volume: bulk(None,)"""
        self.assertEqual(seen(volume.bulk, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Volume: bulk([1],)"""
        self.assertEqual(seen(volume.bulk, ([1],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Volume: bulk([],)"""
        self.assertEqual(seen(volume.bulk, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Volume: bulk(b'5',)"""
        self.assertEqual(seen(volume.bulk, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Volume: bulk({'a': 1},)"""
        self.assertEqual(seen(volume.bulk, ({'a': 1},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Volume, R02.1-Volume: bulk(50000,) then (-1,) then (0,) then (50000,)"""
        self.assertEqual(seen(volume.bulk, (50000,)), ('int', 10))
        self.assertEqual(seen(volume.bulk, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(volume.bulk, (0,)), ('int', 0))
        self.assertEqual(seen(volume.bulk, (50000,)), ('int', 10))
