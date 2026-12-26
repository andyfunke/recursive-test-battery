"""From the specification, by key@revision:
R01.1-Mono cascade07-printshop:10042003000000000000@d06670b5a498dcba81a903f545a9f03602b0e643f380ccf7b7baf02062660dea
R02.1-Mono cascade07-printshop:10042004000000000000@9737c5118ad4ba9626338791aa33eb139d76c8e00ee306ff48247b98182457a6
"""
import unittest
import importlib
import mono


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Mono(unittest.TestCase):

    def test_01(self):
        """R01.1-Mono, R02.1-Mono: mono(0,)"""
        self.assertEqual(seen(mono.mono, (0,)), ('int', 0))

    def test_02(self):
        """R01.1-Mono: mono(-1,)"""
        self.assertEqual(seen(mono.mono, (-1,), 'ValueError'), ('refuses', 'ValueError'))

    def test_03(self):
        """R01.1-Mono, R02.1-Mono: mono(2,)"""
        self.assertEqual(seen(mono.mono, (2,)), ('int', 8))

    def test_04(self):
        """R01.1-Mono, R02.1-Mono: mono(3,)"""
        self.assertEqual(seen(mono.mono, (3,)), ('int', 16))

    def test_05(self):
        """R01.1-Mono, R02.1-Mono: mono(4,)"""
        self.assertEqual(seen(mono.mono, (4,)), ('int', 16))

    def test_06(self):
        """R01.1-Mono, R02.1-Mono: mono(200,)"""
        self.assertEqual(seen(mono.mono, (200,)), ('int', 800))

    def test_07(self):
        """R01.1-Mono: mono(201,)"""
        self.assertEqual(seen(mono.mono, (201,), 'ValueError'), ('refuses', 'ValueError'))

    def test_08(self):
        """R01.1-Mono: mono('',)"""
        self.assertEqual(seen(mono.mono, ('',), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R01.1-Mono: mono('1',)"""
        self.assertEqual(seen(mono.mono, ('1',), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Mono: mono(1.0,)"""
        self.assertEqual(seen(mono.mono, (1.0,), 'ValueError'), ('refuses', 'ValueError'))

    def test_11(self):
        """R01.1-Mono: mono(1.5,)"""
        self.assertEqual(seen(mono.mono, (1.5,), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Mono: mono(False,)"""
        self.assertEqual(seen(mono.mono, (False,), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Mono: mono(None,)"""
        self.assertEqual(seen(mono.mono, (None,), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Mono: mono([100],)"""
        self.assertEqual(seen(mono.mono, ([100],), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Mono: mono([],)"""
        self.assertEqual(seen(mono.mono, ([],), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Mono: mono(b'5',)"""
        self.assertEqual(seen(mono.mono, (b'5',), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Mono: mono({'a': 100},)"""
        self.assertEqual(seen(mono.mono, ({'a': 100},), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Mono, R02.1-Mono: mono(200,) then (-1,) then (0,) then (200,)"""
        self.assertEqual(seen(mono.mono, (200,)), ('int', 800))
        self.assertEqual(seen(mono.mono, (-1,), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(mono.mono, (0,)), ('int', 0))
        self.assertEqual(seen(mono.mono, (200,)), ('int', 800))
