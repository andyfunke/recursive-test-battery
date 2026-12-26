"""From the specification, by key@revision:
R15.1-Boxoffice cascade09-tickets:10042011000000000000@e3ef2f4c7d58f6c3241db7c618bfce98e575584d425a07e9220e26a973289980
R16.1-Boxoffice cascade09-tickets:10042012000000000000@76fbd71baef1134c6b7ea35f91ecb3e043afc9f807a2909382a37a3d5d67578b
"""
import unittest
import importlib
import boxoffice


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Boxoffice(unittest.TestCase):

    def test_01(self):
        """R15.1-Boxoffice: price(0,)"""
        self.assertEqual(seen(boxoffice.price, (0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R15.1-Boxoffice, R16.1-Boxoffice: price(1,)"""
        self.assertEqual(seen(boxoffice.price, (1,)), ('int', 800))

    def test_03(self):
        """R15.1-Boxoffice, R16.1-Boxoffice: price(2,)"""
        self.assertEqual(seen(boxoffice.price, (2,)), ('int', 1600))

    def test_04(self):
        """R15.1-Boxoffice, R16.1-Boxoffice: price(12,)"""
        self.assertEqual(seen(boxoffice.price, (12,)), ('int', 9600))

    def test_05(self):
        """R15.1-Boxoffice: price(13,)"""
        self.assertEqual(seen(boxoffice.price, (13,), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R15.1-Boxoffice: price('',)"""
        self.assertEqual(seen(boxoffice.price, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R15.1-Boxoffice: price('1',)"""
        self.assertEqual(seen(boxoffice.price, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R15.1-Boxoffice: price(1.0,)"""
        self.assertEqual(seen(boxoffice.price, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R15.1-Boxoffice: price(1.5,)"""
        self.assertEqual(seen(boxoffice.price, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R15.1-Boxoffice: price(None,)"""
        self.assertEqual(seen(boxoffice.price, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R15.1-Boxoffice: price(True,)"""
        self.assertEqual(seen(boxoffice.price, (True,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R15.1-Boxoffice: price([11],)"""
        self.assertEqual(seen(boxoffice.price, ([11],), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R15.1-Boxoffice: price([],)"""
        self.assertEqual(seen(boxoffice.price, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R15.1-Boxoffice: price(b'5',)"""
        self.assertEqual(seen(boxoffice.price, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R15.1-Boxoffice: price({'a': 11},)"""
        self.assertEqual(seen(boxoffice.price, ({'a': 11},), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R15.1-Boxoffice, R16.1-Boxoffice: price(12,) then (0,) then (1,) then (12,)"""
        self.assertEqual(seen(boxoffice.price, (12,)), ('int', 9600))
        self.assertEqual(seen(boxoffice.price, (0,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(boxoffice.price, (1,)), ('int', 800))
        self.assertEqual(seen(boxoffice.price, (12,)), ('int', 9600))
