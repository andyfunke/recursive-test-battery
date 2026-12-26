"""From the specification, by key@revision:
R01.1-Cartons cascade10-dispatch:10042003000000000000@5a8e9ecec1a53ed2b2578b0fa96c3ba3bdad3358f610ccc4e62ec435fe2c26ea
R02.1-Cartons cascade10-dispatch:10042004000000000000@7c5b36ce2ab59354f03f1caeffb47990ea474fcb4e8c9a0f8ab0258a1722b3ce
"""
import unittest
import importlib
import cartons


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Cartons(unittest.TestCase):

    def test_01(self):
        """R01.1-Cartons, R02.1-Cartons: cartons(0,)"""
        self.assertEqual(seen(cartons.cartons, (0,)), ('int', 0))

    def test_02(self):
        """R01.1-Cartons: cartons(-1,)"""
        self.assertEqual(seen(cartons.cartons, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R01.1-Cartons, R02.1-Cartons: cartons(10,)"""
        self.assertEqual(seen(cartons.cartons, (10,)), ('int', 1))

    def test_04(self):
        """R01.1-Cartons, R02.1-Cartons: cartons(11,)"""
        self.assertEqual(seen(cartons.cartons, (11,)), ('int', 2))

    def test_05(self):
        """R01.1-Cartons, R02.1-Cartons: cartons(20,)"""
        self.assertEqual(seen(cartons.cartons, (20,)), ('int', 2))

    def test_06(self):
        """R01.1-Cartons, R02.1-Cartons: cartons(120,)"""
        self.assertEqual(seen(cartons.cartons, (120,)), ('int', 12))

    def test_07(self):
        """R01.1-Cartons: cartons(121,)"""
        self.assertEqual(seen(cartons.cartons, (121,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Cartons: cartons('',)"""
        self.assertEqual(seen(cartons.cartons, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Cartons: cartons('1',)"""
        self.assertEqual(seen(cartons.cartons, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Cartons: cartons(1.0,)"""
        self.assertEqual(seen(cartons.cartons, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Cartons: cartons(1.5,)"""
        self.assertEqual(seen(cartons.cartons, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Cartons: cartons(False,)"""
        self.assertEqual(seen(cartons.cartons, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Cartons: cartons(None,)"""
        self.assertEqual(seen(cartons.cartons, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Cartons: cartons([10],)"""
        self.assertEqual(seen(cartons.cartons, ([10],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Cartons: cartons([],)"""
        self.assertEqual(seen(cartons.cartons, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Cartons: cartons(b'5',)"""
        self.assertEqual(seen(cartons.cartons, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Cartons: cartons({'a': 10},)"""
        self.assertEqual(seen(cartons.cartons, ({'a': 10},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Cartons, R02.1-Cartons: cartons(120,) then (-1,) then (0,) then (120,)"""
        self.assertEqual(seen(cartons.cartons, (120,)), ('int', 12))
        self.assertEqual(seen(cartons.cartons, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(cartons.cartons, (0,)), ('int', 0))
        self.assertEqual(seen(cartons.cartons, (120,)), ('int', 12))
