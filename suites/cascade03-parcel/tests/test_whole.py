"""From the specification, by key@revision:
R03.1-Mass cascade03-parcel:10042005000000000000@d81ca533c027d1997a0fbb03083cdd1e1689768860444bc68c0141717ab3ff95
R04.1-Mass cascade03-parcel:10042006000000000000@d0cca401095df44550be43c8b8f5b322b0881c71b9322db58f1c6d2b91045df5
R05.1-Mass cascade03-parcel:10042007000000000000@cc1330f0b0f1373b776f108200a993396496cb6760de9ee9272cb4dc80818893
R01.1-Volume cascade03-parcel:10042003000000000000@c4dda8a888a03a3285ec89c51bded13e4af20f2d601f8c90c7158d968ed94299
R02.1-Volume cascade03-parcel:10042004000000000000@7aa3058317df5938fd9229a0095ca2aca0cb752f17e98be6a37c93212e8833f8
R06.1-Postage cascade03-parcel:10042008000000000000@5ba646c0bff5d88a26049118b57fb18d4cbeaa2381b27baa980ea853be80670c
R07.1-Postage cascade03-parcel:10042009000000000000@4b416740bd9d1b64cfb7ef152707ab4d44cc87780d68f8994f1f9a3efd323770
R08.1-ROOT cascade03-parcel:1004200a000000000000@50ac902f1f4279936866ffa5109cc18063ee6e324f69ab3af6d8415839dc13e4
"""
import unittest
import importlib
import mass
import postage
import volume


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(mass)
        importlib.reload(postage)
        importlib.reload(volume)

    def test_01(self):
        """R08.1-ROOT: postage(heavier)(1, 0)"""
        self.assertEqual(seen(lambda *a: postage.postage(mass.heavier(*a)), (1, 0)), ('int', 375))

    def test_02(self):
        """R08.1-ROOT: postage(heavier)(2, 2)"""
        self.assertEqual(seen(lambda *a: postage.postage(mass.heavier(*a)), (2, 2)), ('int', 450))

    def test_03(self):
        """R08.1-ROOT: postage(heavier)(3, 1)"""
        self.assertEqual(seen(lambda *a: postage.postage(mass.heavier(*a)), (3, 1)), ('int', 525))

    def test_04(self):
        """R08.1-ROOT: postage(heavier)(2, 3)"""
        self.assertEqual(seen(lambda *a: postage.postage(mass.heavier(*a)), (2, 3)), ('int', 525))

    def test_05(self):
        """R05.1-Mass, R07.1-Postage, R08.1-ROOT: postage(heavier)(1, 2)"""
        self.assertEqual(seen(lambda *a: postage.postage(mass.heavier(*a)), (1, 2)), ('int', 450), 'R05.1-Mass R07.1-Postage R08.1-ROOT')
