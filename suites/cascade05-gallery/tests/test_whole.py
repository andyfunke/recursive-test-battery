"""From the specification, by key@revision:
R01.1-Fit cascade05-gallery:10042003000000000000@c18fdd4438e920ac6f98e58950d1388facfb176739d5e741b1fc8a281bb30e14
R02.1-Fit cascade05-gallery:10042004000000000000@d72bb37e7641af5e9439fe45de20acb1c35a95fbbb90c3ed89a168d76d802069
R05.1-Edge cascade05-gallery:10042007000000000000@16d11e406cb17ce8cc957d06be219947b94aedf301ba16d23780d2f0a282de60
R06.1-Edge cascade05-gallery:10042008000000000000@042082c8c27f85b41232ecf2ff6d028c578e34b5a9f0d22c92833e3e7b8f1d99
R07.1-Edge cascade05-gallery:10042009000000000000@96ef0446c3171e79f298ead41a1d4dc0db725bdc71cf1c62ec227cbc305c67c0
R03.1-Inset cascade05-gallery:10042005000000000000@46db4cf9240f4d6f15ae0f3ac3dfb889f64213d71441ea90ca630607f309e7fb
R04.1-Inset cascade05-gallery:10042006000000000000@79cb1df603fc93f5ac2143ed1fa685fcd654ab30b64d5a63d0990991d3b70f16
R08.1-ROOT cascade05-gallery:1004200a000000000000@19dc9a1a0af9c581920b73323f634750ec357f31480429d4035393558e52273f
"""
import unittest
import importlib
import edge
import fit
import inset


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(edge)
        importlib.reload(fit)
        importlib.reload(inset)

    def test_01(self):
        """R08.1-ROOT: inset(fit)(99,)"""
        self.assertEqual(seen(lambda *a: inset.inset(fit.fit(*a)), (99,)), ('int', 30))

    def test_02(self):
        """R08.1-ROOT: inset(fit)(100,)"""
        self.assertEqual(seen(lambda *a: inset.inset(fit.fit(*a)), (100,)), ('int', 30))

    def test_03(self):
        """R08.1-ROOT: inset(fit)(101,)"""
        self.assertEqual(seen(lambda *a: inset.inset(fit.fit(*a)), (101,)), ('int', 29))

    def test_04(self):
        """R02.1-Fit, R04.1-Inset, R08.1-ROOT: inset(fit)(161,)"""
        self.assertEqual(seen(lambda *a: inset.inset(fit.fit(*a)), (161,)), ('int', 0), 'R02.1-Fit+ R04.1-Inset R08.1-ROOT')

    def test_05(self):
        """R02.1-Fit, R04.1-Inset, R08.1-ROOT: inset(fit)(2)"""
        self.assertEqual(seen(lambda *a: inset.inset(fit.fit(*a)), (2,)), ('int', 79), 'R02.1-Fit R04.1-Inset R08.1-ROOT')

    def test_06(self):
        """R02.1-Fit, R04.1-Inset, R08.1-ROOT: inset(fit)(1)"""
        self.assertEqual(seen(lambda *a: inset.inset(fit.fit(*a)), (1,)), ('int', 79), 'R02.1-Fit R04.1-Inset R08.1-ROOT')
