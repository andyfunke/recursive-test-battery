"""From the specification, by key@revision:
R06.1-Postage cascade03-parcel:10042008000000000000@5ba646c0bff5d88a26049118b57fb18d4cbeaa2381b27baa980ea853be80670c
R07.1-Postage cascade03-parcel:10042009000000000000@4b416740bd9d1b64cfb7ef152707ab4d44cc87780d68f8994f1f9a3efd323770
"""
import unittest
import importlib
import postage


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Postage(unittest.TestCase):

    def test_01(self):
        """R06.1-Postage: postage(0,)"""
        self.assertEqual(seen(postage.postage, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R06.1-Postage, R07.1-Postage: postage(1,)"""
        self.assertEqual(seen(postage.postage, (1,)), ('int', 375))

    def test_03(self):
        """R06.1-Postage, R07.1-Postage: postage(2,)"""
        self.assertEqual(seen(postage.postage, (2,)), ('int', 450))

    def test_04(self):
        """R06.1-Postage, R07.1-Postage: postage(3,)"""
        self.assertEqual(seen(postage.postage, (3,)), ('int', 525))

    def test_05(self):
        """R06.1-Postage, R07.1-Postage: postage(20,)"""
        self.assertEqual(seen(postage.postage, (20,)), ('int', 1800))

    def test_06(self):
        """R06.1-Postage: postage(21,)"""
        self.assertEqual(seen(postage.postage, (21,), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R06.1-Postage: postage('',)"""
        self.assertEqual(seen(postage.postage, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R06.1-Postage: postage('1',)"""
        self.assertEqual(seen(postage.postage, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R06.1-Postage: postage(1.0,)"""
        self.assertEqual(seen(postage.postage, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R06.1-Postage: postage(1.5,)"""
        self.assertEqual(seen(postage.postage, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R06.1-Postage: postage(None,)"""
        self.assertEqual(seen(postage.postage, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R06.1-Postage: postage(True,)"""
        self.assertEqual(seen(postage.postage, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R06.1-Postage: postage([10],)"""
        self.assertEqual(seen(postage.postage, ([10],), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R06.1-Postage: postage([],)"""
        self.assertEqual(seen(postage.postage, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R06.1-Postage: postage(b'5',)"""
        self.assertEqual(seen(postage.postage, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R06.1-Postage: postage({'a': 10},)"""
        self.assertEqual(seen(postage.postage, ({'a': 10},), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R06.1-Postage, R07.1-Postage: postage(20,) then (0,) then (1,) then (20,)"""
        self.assertEqual(seen(postage.postage, (20,)), ('int', 1800))
        self.assertEqual(seen(postage.postage, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(postage.postage, (1,)), ('int', 375))
        self.assertEqual(seen(postage.postage, (20,)), ('int', 1800))
