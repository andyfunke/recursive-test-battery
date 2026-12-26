"""From the specification, by key@revision:
R05.1-Edge cascade05-gallery:10042007000000000000@16d11e406cb17ce8cc957d06be219947b94aedf301ba16d23780d2f0a282de60
R06.1-Edge cascade05-gallery:10042008000000000000@042082c8c27f85b41232ecf2ff6d028c578e34b5a9f0d22c92833e3e7b8f1d99
R07.1-Edge cascade05-gallery:10042009000000000000@96ef0446c3171e79f298ead41a1d4dc0db725bdc71cf1c62ec227cbc305c67c0
"""
import unittest
import importlib
import edge


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Edge(unittest.TestCase):

    def test_01(self):
        """R06.1-Edge: right(1, 0)"""
        self.assertEqual(seen(edge.right, (1, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R05.1-Edge, R07.1-Edge: right(0, 2)"""
        self.assertEqual(seen(edge.right, (0, 2)), ('int', 2))

    def test_03(self):
        """R05.1-Edge, R06.1-Edge: right(1, 1)"""
        self.assertEqual(seen(edge.right, (1, 1)), ('int', 2))

    def test_04(self):
        """R05.1-Edge: right(-1, 2)"""
        self.assertEqual(seen(edge.right, (-1, 2), 'ValueError'), ('refuses', 'ValueError'))

    def test_05(self):
        """R05.1-Edge: right(80, 2)"""
        self.assertEqual(seen(edge.right, (80, 2), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R05.1-Edge, R06.1-Edge, R07.1-Edge: right(29, 100)"""
        self.assertEqual(seen(edge.right, (29, 100)), ('int', 129))

    def test_07(self):
        """R05.1-Edge, R06.1-Edge, R07.1-Edge: right(30, 99)"""
        self.assertEqual(seen(edge.right, (30, 99)), ('int', 129))

    def test_08(self):
        """R05.1-Edge, R06.1-Edge, R07.1-Edge: right(30, 100)"""
        self.assertEqual(seen(edge.right, (30, 100)), ('int', 130))

    def test_09(self):
        """R06.1-Edge: right(1, 161)"""
        self.assertEqual(seen(edge.right, (1, 161), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R05.1-Edge, R06.1-Edge: right(79, 160)"""
        self.assertEqual(seen(edge.right, (79, 160)), ('int', 239))

    def test_11(self):
        """R06.1-Edge: right(0, '')"""
        self.assertEqual(seen(edge.right, (0, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R06.1-Edge: right(0, '1')"""
        self.assertEqual(seen(edge.right, (0, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R06.1-Edge: right(0, 1.0)"""
        self.assertEqual(seen(edge.right, (0, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R06.1-Edge: right(0, 1.5)"""
        self.assertEqual(seen(edge.right, (0, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R06.1-Edge: right(0, None)"""
        self.assertEqual(seen(edge.right, (0, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R06.1-Edge: right(0, True)"""
        self.assertEqual(seen(edge.right, (0, True), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R06.1-Edge: right(0, [159])"""
        self.assertEqual(seen(edge.right, (0, [159]), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R06.1-Edge: right(0, [])"""
        self.assertEqual(seen(edge.right, (0, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R06.1-Edge: right(0, b'5')"""
        self.assertEqual(seen(edge.right, (0, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R06.1-Edge: right(0, {'a': 159})"""
        self.assertEqual(seen(edge.right, (0, {'a': 159}), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R05.1-Edge: right('', 1)"""
        self.assertEqual(seen(edge.right, ('', 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R05.1-Edge: right('1', 1)"""
        self.assertEqual(seen(edge.right, ('1', 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R05.1-Edge: right(1.0, 1)"""
        self.assertEqual(seen(edge.right, (1.0, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R05.1-Edge: right(1.5, 1)"""
        self.assertEqual(seen(edge.right, (1.5, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R05.1-Edge: right(False, 1)"""
        self.assertEqual(seen(edge.right, (False, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R05.1-Edge: right(None, 1)"""
        self.assertEqual(seen(edge.right, (None, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R05.1-Edge: right([159], 1)"""
        self.assertEqual(seen(edge.right, ([159], 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R05.1-Edge: right([], 1)"""
        self.assertEqual(seen(edge.right, ([], 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R05.1-Edge: right(b'5', 1)"""
        self.assertEqual(seen(edge.right, (b'5', 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R05.1-Edge: right({'a': 159}, 1)"""
        self.assertEqual(seen(edge.right, ({'a': 159}, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R05.1-Edge, R06.1-Edge, R07.1-Edge: right(79, 160) then (1, 0) then (0, 2) then (79, 160)"""
        self.assertEqual(seen(edge.right, (79, 160)), ('int', 239))
        self.assertEqual(seen(edge.right, (1, 0), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(edge.right, (0, 2)), ('int', 2))
        self.assertEqual(seen(edge.right, (79, 160)), ('int', 239))
