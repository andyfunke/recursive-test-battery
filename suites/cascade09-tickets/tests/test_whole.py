"""From the specification, by key@revision:
R15.1-Boxoffice cascade09-tickets:10042011000000000000@e3ef2f4c7d58f6c3241db7c618bfce98e575584d425a07e9220e26a973289980
R16.1-Boxoffice cascade09-tickets:10042012000000000000@76fbd71baef1134c6b7ea35f91ecb3e043afc9f807a2909382a37a3d5d67578b
R01.1-Party cascade09-tickets:10042003000000000000@c96507c5cb6b497c8661270af3521fa448efc9fc9ebb04767274443abb5aa0b0
R02.1-Party cascade09-tickets:10042004000000000000@d31098f4dce4529892d85369bdb07edd880a511ed816247810b6e08e46d48bd5
R03.1-Party cascade09-tickets:10042005000000000000@e414af87b6a713a45102cdff7f8948694c0a25afcdecaf0f74c431f76aa76a6b
R04.1-Window cascade09-tickets:10042006000000000000@0811e3493c7bd5aadc9f7039cbdff249f7f005c9635851de16e10b78f5a4a475
R05.1-Window cascade09-tickets:10042007000000000000@2e690f63f4ed27f1869874dcb4e585aadeafdc599f55d665a0e7bcea22eece90
R06.1-Window cascade09-tickets:10042008000000000000@9f5eef61cea086b9ee80ef7ae7054cc581265421b630b115bbd6a2fbf13a077a
R07.1-Window cascade09-tickets:10042009000000000000@5d31b74e92df5c1f3844a457460a65efa63eb7e0be34af211b0f36240284bbb3
R08.1-Window cascade09-tickets:1004200a000000000000@d9ced1b414a214c6a72369b9609d8b801ff8b78b3c38acdf630da95363215709
R09.1-Window cascade09-tickets:1004200b000000000000@5d6d59077d6dc2e7a2090ea467b429a6885cbc870026620e9b380108532d41fc
R10.1-Window cascade09-tickets:1004200c000000000000@9b114add26faf8069556c997123148217c559b739649b72025a337748e0a26b3
R11.1-Window cascade09-tickets:1004200d000000000000@815953508e14e736d06be17604e61d5a50deff1e47e9b8ec74bda22d0a1dd898
R12.1-Window cascade09-tickets:1004200e000000000000@5951cf2d794d25f14023ca1831cf747613ec5ad6290cc177a0f95391de6b084e
R13.1-Window cascade09-tickets:1004200f000000000000@a7f34f60ea42075610db4b7175a949e9c5c8fad0f6abc0ad7e57a32093d45a63
R14.1-Window cascade09-tickets:10042010000000000000@a9a6147bc1f1706352653af4f927b2528a866f4e94af208c35087b4f45009955
R17.1-ROOT cascade09-tickets:10042013000000000000@c4f3110725f548138afc66311ac543990d3025d0a75d56630b3e77ce38654502
"""
import unittest
import importlib
import boxoffice
import party
import window


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(boxoffice)
        importlib.reload(party)
        importlib.reload(window)

    def test_01(self):
        """R17.1-ROOT: sell(party)(0, 1)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R17.1-ROOT: sell(party)(1, 1)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 1)), ('int', 2))

    def test_03(self):
        """R17.1-ROOT: sell(party)(1, 2)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 2)), ('int', 3))

    def test_04(self):
        """R17.1-ROOT: sell(party)(2, 1)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 1)), ('int', 3))

    def test_05(self):
        """R17.1-ROOT: sell(party)('7', 7), then seats(), then sell(party)(2, 1), then undo(), then sell(6), then undo(), then seats()"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), ('7', 7), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(window.seats, ()), ('int', 12))
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 1)), ('int', 3))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.sell, (6,)), ('int', 6))
        self.assertEqual(seen(window.undo, ()), ('int', 12))
        self.assertEqual(seen(window.seats, ()), ('int', 12))

    def test_06(self):
        """R02.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(6), then sell(party)(5, -1), then sell(2), then undo(), then sell(party)(6, 3), then sell(1), then seats(), then undo(), then undo(), then sell(-1), then sell(party)(1, 0), then seats()"""
        self.assertEqual(seen(window.sell, (6,)), ('int', 6), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (2,)), ('int', 2), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 6), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 3), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 5), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 6), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 0)), ('int', 1), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 5), 'R13.1-Window')

    def test_07(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(2, 1), then sell(11), then seats(), then sell(13), then sell(party)(3, 6), then seats(), then sell(party)(-1, 5), then undo(), then sell(party)(5, 6), then sell(1), then undo(), then sell(party)(6, 2)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 1)), ('int', 3), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (11,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 9), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 6)), ('int', 9), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 0), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 5), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 9), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 6), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 9), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 2)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')

    def test_08(self):
        """R01.1-Party, R03.1-Party, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: undo(), then sell(party)(5, 5), then sell(party)(1, 6), then sell(party)(6, 3), then seats(), then undo(), then sell(party)(-1, 3), then seats(), then seats(), then seats(), then sell(12), then undo()"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 5)), ('int', 10), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 6), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 3), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 2), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 3), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (12,)), ('int', 12), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')

    def test_09(self):
        """R01.1-Party, R02.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(3, 1), then seats(), then sell(0), then sell(2), then sell(party)(1, -1), then sell(party)(3, -1), then sell(party)(0, 2), then sell(party)(5, 0), then seats(), then undo()"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 1)), ('int', 4), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 8), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.sell, (2,)), ('int', 2), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 2), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 0)), ('int', 5), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 1), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 6), 'R11.1-Window R12.1-Window')

    def test_10(self):
        """R02.1-Party, R03.1-Party, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: undo(), then sell(party)(2, 6), then undo(), then sell(11), then undo(), then seats(), then sell(party)(3, 7), then sell(party)(1, 2), then sell(party)(1, 1), then sell(party)(5, 3), then seats(), then sell(11)"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 6)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.sell, (11,)), ('int', 11), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 7), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 2)), ('int', 3), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 1)), ('int', 2), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 3), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 7), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (11,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')

    def test_11(self):
        """R01.1-Party, R02.1-Party, R03.1-Party, R07.1-Window, R08.1-Window, R09.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(3, -1), then seats(), then sell(party)(2, 0), then sell(party)(1, 6), then sell(party)(6, 6), then sell(party)(7, 0)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 0)), ('int', 2), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 6)), ('int', 7), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 6), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (7, 0), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')

    def test_12(self):
        """R01.1-Party, R02.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(2, 6), then sell(party)(3, -1), then undo(), then sell(party)(1, -1), then seats(), then sell(11), then undo(), then sell(party)(0, 0), then sell(13), then sell(party)(3, 1)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 6)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (11,)), ('int', 11), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 0), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 1)), ('int', 4), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')

    def test_13(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: undo(), then sell(party)(-1, 7), then sell(party)(2, 1), then sell(party)(1, 3), then sell(0), then undo(), then sell(party)(-1, 1), then undo(), then sell(1), then seats(), then seats()"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 7), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 1)), ('int', 3), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 3)), ('int', 4), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 9), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 1), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 8), 'R13.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 8), 'R13.1-Window')

    def test_14(self):
        """R02.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(5, 3), then seats(), then sell(party)(1, 3), then sell(party)(6, 0), then undo(), then seats(), then sell(party)(6, 6), then sell(party)(6, -1), then sell(12), then sell(1), then sell(0)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 3)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 4), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 3)), ('int', 4), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 0), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 4), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 4), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 6), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (12,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')

    def test_15(self):
        """R02.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R13.1-Window, R17.1-ROOT: undo(), then sell(party)(6, 3), then sell(party)(1, 2), then seats(), then sell(11), then sell(13), then sell(12), then sell(party)(2, 7), then sell(party)(2, -1), then sell(party)(5, 5)"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 3)), ('int', 9), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 2)), ('int', 3), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 0), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (11,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.sell, (12,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 7), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 5), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')

    def test_16(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: seats(), then sell(party)(6, 2), then sell(0), then undo(), then sell(party)(7, 2), then sell(12), then undo(), then sell(1), then sell(party)(2, 5), then sell(1), then sell(party)(7, 6)"""
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 2)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (7, 2), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (12,)), ('int', 12), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 5)), ('int', 7), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (7, 6), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')

    def test_17(self):
        """R01.1-Party, R02.1-Party, R03.1-Party, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: seats(), then sell(party)(2, 6), then undo(), then seats(), then sell(party)(-1, 7), then sell(party)(6, 6), then sell(party)(3, -1), then undo(), then sell(party)(6, -1), then sell(party)(5, 1), then sell(party)(2, 7)"""
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 6)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 7), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 6)), ('int', 12), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 1)), ('int', 6), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 7), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')

    def test_18(self):
        """R03.1-Party, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: undo(), then sell(party)(3, 5), then sell(party)(2, 1), then seats(), then undo(), then sell(2), then undo(), then undo(), then sell(party)(2, 2)"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 5)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 1)), ('int', 3), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 1), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 4), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.sell, (2,)), ('int', 2), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 4), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 2)), ('int', 4), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')

    def test_19(self):
        """R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: seats(), then undo(), then sell(party)(6, 2), then undo(), then sell(13), then sell(party)(1, 0), then sell(party)(6, 6)"""
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 2)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 0)), ('int', 1), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 6), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')

    def test_20(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: seats(), then seats(), then sell(party)(5, 0), then seats(), then seats(), then sell(party)(1, 3), then sell(12), then sell(party)(0, 1), then undo(), then sell(13)"""
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 0)), ('int', 5), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 7), 'R13.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 7), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 3)), ('int', 4), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (12,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 1), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 7), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')

    def test_21(self):
        """R02.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: seats(), then sell(party)(6, 7), then seats(), then sell(13), then seats(), then sell(party)(6, 6), then seats(), then undo(), then sell(party)(1, 1)"""
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 7), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 6)), ('int', 12), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 0), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 1)), ('int', 2), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')

    def test_22(self):
        """R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(5, 0), then sell(-1), then sell(1), then seats(), then sell(-1), then sell(party)(3, 5), then undo(), then seats(), then undo()"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 0)), ('int', 5), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 6), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 5), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 7), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 7), 'R13.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')

    def test_23(self):
        """R01.1-Party, R03.1-Party, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: undo(), then sell(party)(7, 1), then sell(11), then seats(), then sell(party)(6, 6), then sell(party)(2, 2), then undo(), then undo(), then seats()"""
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (7, 1), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (11,)), ('int', 11), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 1), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 6), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 2), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')

    def test_24(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(0), then undo(), then sell(6), then seats(), then sell(party)(1, 1), then sell(1), then seats(), then undo(), then sell(party)(0, 2), then sell(1), then sell(party)(1, 0)"""
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(window.sell, (6,)), ('int', 6), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 6), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 1)), ('int', 2), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 3), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 4), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 2), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 0)), ('int', 1), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')

    def test_25(self):
        """R01.1-Party, R02.1-Party, R03.1-Party, R06.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(2, 5), then undo(), then sell(party)(2, 7), then seats(), then sell(party)(-1, 7), then sell(0)"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 5)), ('int', 7), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 7), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 7), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (0,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')

    def test_26(self):
        """R01.1-Party, R02.1-Party, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: seats(), then undo(), then seats(), then seats(), then sell(party)(6, -1), then sell(party)(7, 7), then sell(12), then undo()"""
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 12), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (7, 7), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (12,)), ('int', 12), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')

    def test_27(self):
        """R01.1-Party, R02.1-Party, R03.1-Party, R07.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(11), then seats(), then sell(party)(2, -1), then sell(6), then sell(party)(3, 0), then sell(party)(-1, 7), then undo(), then sell(party)(1, 6), then sell(1)"""
        self.assertEqual(seen(window.sell, (11,)), ('int', 11), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 1), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, -1), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.sell, (6,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 0), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (-1, 7), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (1, 6)), ('int', 7), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')

    def test_28(self):
        """R02.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(11), then sell(11), then seats(), then sell(party)(6, 7), then undo(), then sell(13), then sell(party)(5, 0), then sell(party)(2, 0), then seats(), then undo()"""
        self.assertEqual(seen(window.sell, (11,)), ('int', 11), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.sell, (11,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(window.seats, ()), ('int', 1), 'R13.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 7), 'ValueError'), ('refuses', 'ValueError'), 'R02.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(window.sell, (13,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (5, 0)), ('int', 5), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 0)), ('int', 2), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 5), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 7), 'R11.1-Window R12.1-Window')

    def test_29(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R11.1-Window, R12.1-Window, R17.1-ROOT: sell(11), then sell(6), then undo(), then sell(party)(2, 0), then sell(-1), then sell(party)(6, 2), then sell(1), then sell(party)(0, 3)"""
        self.assertEqual(seen(window.sell, (11,)), ('int', 11), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(window.sell, (6,), 'PermissionError'), ('refuses', 'PermissionError'), 'R07.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 12), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 0)), ('int', 2), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 2)), ('int', 8), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.sell, (1,)), ('int', 1), 'R08.1-Window R09.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 3), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')

    def test_30(self):
        """R01.1-Party, R03.1-Party, R06.1-Window, R07.1-Window, R08.1-Window, R09.1-Window, R10.1-Window, R11.1-Window, R12.1-Window, R13.1-Window, R17.1-ROOT: sell(party)(3, 3), then sell(party)(3, 2), then sell(party)(2, 5), then seats(), then undo(), then sell(party)(0, 7), then undo(), then sell(party)(6, 0), then seats(), then sell(-1), then undo()"""
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 3)), ('int', 6), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (3, 2)), ('int', 5), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (2, 5), 'PermissionError'), ('refuses', 'PermissionError'), 'R03.1-Party R07.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 1), 'R13.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 6), 'R11.1-Window R12.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (0, 7), 'ValueError'), ('refuses', 'ValueError'), 'R01.1-Party R17.1-ROOT')
        self.assertEqual(seen(window.undo, (), 'LookupError'), ('refuses', 'LookupError'), 'R10.1-Window')
        self.assertEqual(seen(lambda *a: window.sell(party.party(*a)), (6, 0)), ('int', 6), 'R03.1-Party R08.1-Window R09.1-Window R17.1-ROOT')
        self.assertEqual(seen(window.seats, ()), ('int', 0), 'R13.1-Window')
        self.assertEqual(seen(window.sell, (-1,), 'ValueError'), ('refuses', 'ValueError'), 'R06.1-Window')
        self.assertEqual(seen(window.undo, ()), ('int', 6), 'R11.1-Window R12.1-Window')
