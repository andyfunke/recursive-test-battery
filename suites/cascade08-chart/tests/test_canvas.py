"""From the specification, by key@revision:
R09.1-Canvas cascade08-chart:1004200b000000000000@c2d158eaab7b0a42a540d697bc26d56c75b81fc4356166a0c30a31d3b7e9063a
R10.1-Canvas cascade08-chart:1004200c000000000000@963a576aece1ceb05df30ae4bc8ef7be7a53c47d34306ec6df044e589169dcce
"""
import unittest
import importlib
import canvas


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Canvas(unittest.TestCase):

    def test_01(self):
        """R09.1-Canvas, R10.1-Canvas: top(0,)"""
        self.assertEqual(seen(canvas.top, (0,)), ('int', 110))

    def test_02(self):
        """R09.1-Canvas: top(-1,)"""
        self.assertEqual(seen(canvas.top, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R09.1-Canvas, R10.1-Canvas: top(25,)"""
        self.assertEqual(seen(canvas.top, (25,)), ('int', 85))

    def test_04(self):
        """R09.1-Canvas, R10.1-Canvas: top(26,)"""
        self.assertEqual(seen(canvas.top, (26,)), ('int', 84))

    def test_05(self):
        """R09.1-Canvas, R10.1-Canvas: top(100,)"""
        self.assertEqual(seen(canvas.top, (100,)), ('int', 10))

    def test_06(self):
        """R09.1-Canvas: top(101,)"""
        self.assertEqual(seen(canvas.top, (101,), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R09.1-Canvas: top('',)"""
        self.assertEqual(seen(canvas.top, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R09.1-Canvas: top('1',)"""
        self.assertEqual(seen(canvas.top, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R09.1-Canvas: top(1.0,)"""
        self.assertEqual(seen(canvas.top, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R09.1-Canvas: top(1.5,)"""
        self.assertEqual(seen(canvas.top, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R09.1-Canvas: top(False,)"""
        self.assertEqual(seen(canvas.top, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R09.1-Canvas: top(None,)"""
        self.assertEqual(seen(canvas.top, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R09.1-Canvas: top([100],)"""
        self.assertEqual(seen(canvas.top, ([100],), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R09.1-Canvas: top([],)"""
        self.assertEqual(seen(canvas.top, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R09.1-Canvas: top(b'5',)"""
        self.assertEqual(seen(canvas.top, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R09.1-Canvas: top({'a': 100},)"""
        self.assertEqual(seen(canvas.top, ({'a': 100},), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R09.1-Canvas, R10.1-Canvas: top(0,) then (-1,) then (25,) then (0,)"""
        self.assertEqual(seen(canvas.top, (0,)), ('int', 110))
        self.assertEqual(seen(canvas.top, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(canvas.top, (25,)), ('int', 85))
        self.assertEqual(seen(canvas.top, (0,)), ('int', 110))
