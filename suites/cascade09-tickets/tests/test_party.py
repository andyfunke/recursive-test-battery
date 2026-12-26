"""From the specification, by key@revision:
R01.1-Party cascade09-tickets:10042003000000000000@c96507c5cb6b497c8661270af3521fa448efc9fc9ebb04767274443abb5aa0b0
R02.1-Party cascade09-tickets:10042004000000000000@d31098f4dce4529892d85369bdb07edd880a511ed816247810b6e08e46d48bd5
R03.1-Party cascade09-tickets:10042005000000000000@e414af87b6a713a45102cdff7f8948694c0a25afcdecaf0f74c431f76aa76a6b
"""
import unittest
import importlib
import party


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Party(unittest.TestCase):

    def test_01(self):
        """R01.1-Party: party(0, 1)"""
        self.assertEqual(seen(party.party, (0, 1), 'ValueError'), ('refuses', 'ValueError'))

    def test_02(self):
        """R01.1-Party, R02.1-Party: party(1, 0)"""
        self.assertEqual(seen(party.party, (1, 0)), ('int', 1))

    def test_03(self):
        """R02.1-Party: party(1, -1)"""
        self.assertEqual(seen(party.party, (1, -1), 'ValueError'), ('refuses', 'ValueError'))

    def test_04(self):
        """R01.1-Party, R03.1-Party: party(1, 1)"""
        self.assertEqual(seen(party.party, (1, 1)), ('int', 2))

    def test_05(self):
        """R01.1-Party, R02.1-Party, R03.1-Party: party(2, 3)"""
        self.assertEqual(seen(party.party, (2, 3)), ('int', 5))

    def test_06(self):
        """R01.1-Party, R02.1-Party, R03.1-Party: party(3, 2)"""
        self.assertEqual(seen(party.party, (3, 2)), ('int', 5))

    def test_07(self):
        """R01.1-Party, R02.1-Party, R03.1-Party: party(2, 4)"""
        self.assertEqual(seen(party.party, (2, 4)), ('int', 6))

    def test_08(self):
        """R01.1-Party: party(7, 0)"""
        self.assertEqual(seen(party.party, (7, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_09(self):
        """R02.1-Party: party(1, 7)"""
        self.assertEqual(seen(party.party, (1, 7), 'ValueError'), ('refuses', 'ValueError'))

    def test_10(self):
        """R01.1-Party, R02.1-Party: party(6, 6)"""
        self.assertEqual(seen(party.party, (6, 6)), ('int', 12))

    def test_11(self):
        """R01.1-Party: party('', 0)"""
        self.assertEqual(seen(party.party, ('', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_12(self):
        """R01.1-Party: party('1', 0)"""
        self.assertEqual(seen(party.party, ('1', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_13(self):
        """R01.1-Party: party(1.0, 0)"""
        self.assertEqual(seen(party.party, (1.0, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_14(self):
        """R01.1-Party: party(1.5, 0)"""
        self.assertEqual(seen(party.party, (1.5, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_15(self):
        """R01.1-Party: party(None, 0)"""
        self.assertEqual(seen(party.party, (None, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_16(self):
        """R01.1-Party: party(True, 0)"""
        self.assertEqual(seen(party.party, (True, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_17(self):
        """R01.1-Party: party([1], 0)"""
        self.assertEqual(seen(party.party, ([1], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_18(self):
        """R01.1-Party: party([], 0)"""
        self.assertEqual(seen(party.party, ([], 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_19(self):
        """R01.1-Party: party(b'5', 0)"""
        self.assertEqual(seen(party.party, (b'5', 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_20(self):
        """R01.1-Party: party({'a': 1}, 0)"""
        self.assertEqual(seen(party.party, ({'a': 1}, 0), 'ValueError'), ('refuses', 'ValueError'))

    def test_21(self):
        """R02.1-Party: party(1, '')"""
        self.assertEqual(seen(party.party, (1, ''), 'ValueError'), ('refuses', 'ValueError'))

    def test_22(self):
        """R02.1-Party: party(1, '1')"""
        self.assertEqual(seen(party.party, (1, '1'), 'ValueError'), ('refuses', 'ValueError'))

    def test_23(self):
        """R02.1-Party: party(1, 1.0)"""
        self.assertEqual(seen(party.party, (1, 1.0), 'ValueError'), ('refuses', 'ValueError'))

    def test_24(self):
        """R02.1-Party: party(1, 1.5)"""
        self.assertEqual(seen(party.party, (1, 1.5), 'ValueError'), ('refuses', 'ValueError'))

    def test_25(self):
        """R02.1-Party: party(1, False)"""
        self.assertEqual(seen(party.party, (1, False), 'ValueError'), ('refuses', 'ValueError'))

    def test_26(self):
        """R02.1-Party: party(1, None)"""
        self.assertEqual(seen(party.party, (1, None), 'ValueError'), ('refuses', 'ValueError'))

    def test_27(self):
        """R02.1-Party: party(1, [1])"""
        self.assertEqual(seen(party.party, (1, [1]), 'ValueError'), ('refuses', 'ValueError'))

    def test_28(self):
        """R02.1-Party: party(1, [])"""
        self.assertEqual(seen(party.party, (1, []), 'ValueError'), ('refuses', 'ValueError'))

    def test_29(self):
        """R02.1-Party: party(1, b'5')"""
        self.assertEqual(seen(party.party, (1, b'5'), 'ValueError'), ('refuses', 'ValueError'))

    def test_30(self):
        """R02.1-Party: party(1, {'a': 1})"""
        self.assertEqual(seen(party.party, (1, {'a': 1}), 'ValueError'), ('refuses', 'ValueError'))

    def test_31(self):
        """R01.1-Party, R02.1-Party, R03.1-Party: party(6, 6) then (0, 1) then (1, 0) then (6, 6)"""
        self.assertEqual(seen(party.party, (6, 6)), ('int', 12))
        self.assertEqual(seen(party.party, (0, 1), 'ValueError'), ('refuses', 'ValueError'))
        self.assertEqual(seen(party.party, (1, 0)), ('int', 1))
        self.assertEqual(seen(party.party, (6, 6)), ('int', 12))
