"""From the specification, by key@revision:
R01.1-Scale cascade08-chart:10042003000000000000@2116e818df6ca9d2e3919d23c083397a347494c334b5ed8b9ea4de23e5fe2262
R02.1-Scale cascade08-chart:10042004000000000000@2fed45052eee86d1b487b44810be15fb85fbd915be7bead0bc87c5dba89c1b0f
"""
import unittest
import importlib
import scale


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Scale(unittest.TestCase):

    def test_01(self):
        """R01.1-Scale, R02.1-Scale: scale(0,)"""
        self.assertEqual(seen(scale.scale, (0,)), ('int', 100))

    def test_02(self):
        """R01.1-Scale: scale(-1,)"""
        self.assertEqual(seen(scale.scale, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R01.1-Scale, R02.1-Scale: scale(1,)"""
        self.assertEqual(seen(scale.scale, (1,)), ('int', 200))

    def test_04(self):
        """R01.1-Scale: scale(2,)"""
        self.assertEqual(seen(scale.scale, (2,), 'ValueError'), ('refuses', 'ValueError'))

    def test_05(self):
        """R01.1-Scale: scale('',)"""
        self.assertEqual(seen(scale.scale, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_06(self):
        """R01.1-Scale: scale('1',)"""
        self.assertEqual(seen(scale.scale, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_07(self):
        """R01.1-Scale: scale(1.0,)"""
        self.assertEqual(seen(scale.scale, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Scale: scale(False,)"""
        self.assertEqual(seen(scale.scale, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Scale: scale(None,)"""
        self.assertEqual(seen(scale.scale, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Scale: scale([100],)"""
        self.assertEqual(seen(scale.scale, ([100],), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Scale: scale([],)"""
        self.assertEqual(seen(scale.scale, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Scale: scale(b'5',)"""
        self.assertEqual(seen(scale.scale, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Scale: scale({'a': 100},)"""
        self.assertEqual(seen(scale.scale, ({'a': 100},), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Scale, R02.1-Scale: scale(1,) then (-1,) then (0,) then (1,)"""
        self.assertEqual(seen(scale.scale, (1,)), ('int', 200))
        self.assertEqual(seen(scale.scale, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(scale.scale, (0,)), ('int', 100))
        self.assertEqual(seen(scale.scale, (1,)), ('int', 200))
