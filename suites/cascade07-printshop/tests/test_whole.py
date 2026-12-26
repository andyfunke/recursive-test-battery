"""From the specification, by key@revision:
R03.1-Colour cascade07-printshop:10042005000000000000@6e39e6bffd26a3eb13f8989e01c9ed03f7f3da919f445a7fac444d39712878a5
R04.1-Colour cascade07-printshop:10042006000000000000@a00314179b66d86369b97129f559215b0c600e8bbeea1a3db65e23c4aad79e26
R08.1-Invoice cascade07-printshop:1004200a000000000000@b935aed59969648af118658720fc177bf24180c92ad73e5453bc84d4609bdad5
R09.1-Invoice cascade07-printshop:1004200b000000000000@92f3ce0962f700775b357c753929f36a278119a453b3362b821177ef94d9d067
R10.1-Invoice cascade07-printshop:1004200c000000000000@10cbb5476bb93e6c6f06643615c8c7dff9dfac19bc5749ac9bcb91dfd386f15d
R01.1-Mono cascade07-printshop:10042003000000000000@d06670b5a498dcba81a903f545a9f03602b0e643f380ccf7b7baf02062660dea
R02.1-Mono cascade07-printshop:10042004000000000000@9737c5118ad4ba9626338791aa33eb139d76c8e00ee306ff48247b98182457a6
R05.1-Subtotal cascade07-printshop:10042007000000000000@070850e61aee5264a064a5392b6da5d5e8d49bf047263e5860df02f0454b7dc3
R06.1-Subtotal cascade07-printshop:10042008000000000000@7681c6492a187ac94e26135d36830ba696b8ab3153e2573529c1673cd0e3fdf5
R07.1-Subtotal cascade07-printshop:10042009000000000000@8a6f13d03c829dcaac043a1059ee136666d783ea9de7a5911dab8b8b37a32b5b
R11.1-ROOT cascade07-printshop:1004200d000000000000@c2edc9c1da7da6ed6182a4b146c0af9b7b318b9f1bbc957b3013010615d6705f
"""
import unittest
import importlib
import colour
import invoice
import mono
import subtotal


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(colour)
        importlib.reload(invoice)
        importlib.reload(mono)
        importlib.reload(subtotal)

    def test_01(self):
        """R11.1-ROOT: due(combine)(38, 0)"""
        self.assertEqual(seen(lambda *a: invoice.due(subtotal.combine(*a)), (38, 0)), ('int', 63))

    def test_02(self):
        """R11.1-ROOT: due(combine)(8, 30)"""
        self.assertEqual(seen(lambda *a: invoice.due(subtotal.combine(*a)), (8, 30)), ('int', 63))

    def test_03(self):
        """R11.1-ROOT: due(combine)(8, 60)"""
        self.assertEqual(seen(lambda *a: invoice.due(subtotal.combine(*a)), (8, 60)), ('int', 93))

    def test_04(self):
        """R11.1-ROOT: due(combine)(1, 801)"""
        self.assertEqual(seen(lambda *a: invoice.due(subtotal.combine(*a)), (1, 801)), ('int', 827))

    def test_05(self):
        """R07.1-Subtotal, R10.1-Invoice, R11.1-ROOT: due(combine)(0, 1)"""
        self.assertEqual(seen(lambda *a: invoice.due(subtotal.combine(*a)), (0, 1)), ('int', 26), 'R07.1-Subtotal R10.1-Invoice R11.1-ROOT')

    def test_06(self):
        """R07.1-Subtotal, R09.1-Invoice, R11.1-ROOT: due(combine)(0, 0)"""
        self.assertEqual(seen(lambda *a: invoice.due(subtotal.combine(*a)), (0, 0)), ('int', 0), 'R07.1-Subtotal R09.1-Invoice R11.1-ROOT')
