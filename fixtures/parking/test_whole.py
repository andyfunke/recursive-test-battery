"""From the specification, by key@revision:
R01.1-Duration constellation:10032003000000000000@7cf596a933e78520bb0ed40793156bd65ebd8368c200da926d463bb52d2b3304
R01.2-Duration constellation:10032004000000000000@7607a8b631db582ac219a68483269c69d452365f294bda73731109ec9488ed26
R01.3-Duration constellation:10032005000000000000@da6012b3fcf0edb2ab9380a30349bfb98049ea79fe77e7e634cc7a96a1436738
R02.1-Duration constellation:10032006000000000000@e825b01a6f5ad4acaae4094c65ff4b9780be31494f0c4c7abf14306f6d574d02
R02.2-Duration constellation:10032007000000000000@88f8cd54cdaa4e598255c29ef051c836c873fbea7e99f8215cf8fbd6a1ffac86
R03.1-Duration constellation:10032008000000000000@6cc60b57fc8c9c7f73895898ffccca53f635ad5a4db1f7dabb8ad558e2f79e22
R03.2-Duration constellation:10032009000000000000@18216f820105672ed0be337739dd1cc4b0e7086718038150fb5bf7b582366596
R04.1-Fee constellation:1003200a000000000000@bd1fddadf5f8c051bbff38158f056a3b101de62f59cd9d9e426bd13331ff1a94
R05.1-Fee constellation:1003200b000000000000@66a882c5fbfd08256ac0da22c7e9ae48d94de584321230fadbef33ff70a58bde
R06.1-Fee constellation:1003200c000000000000@ea6968b349e672bec0f0f18aa49f3f7d515653c0529da1d3a34002bc69012554
R07.1-ROOT constellation:1003200d000000000000@84ab30c6b83f18f9187075ebb0c7fafe41574c21c66a153676832703d0c7b377
"""
import unittest
import importlib
import duration
import fee


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(duration)
        importlib.reload(fee)

    def test_01(self):
        """R01.1-Duration, R02.1-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(0, 1)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (0, 1)), ('int', 0), 'R01.1-Duration R02.1-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_02(self):
        """R07.1-ROOT: fee_cents(billable_minutes)(600, 630)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (600, 630)), ('int', 150))

    def test_03(self):
        """R07.1-ROOT: fee_cents(billable_minutes)(600, 631)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (600, 631)), ('int', 300))

    def test_04(self):
        """R07.1-ROOT: fee_cents(billable_minutes)(1430, 21)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (1430, 21)), ('int', 300))

    def test_05(self):
        """R01.2-Duration, R02.2-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(1, 0)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (1, 0)), ('int', 2000), 'R01.2-Duration R02.2-Duration R04.1-Fee R05.1-Fee+ R07.1-ROOT')

    def test_06(self):
        """R01.1-Duration, R02.1-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(0, 10)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (0, 10)), ('int', 0), 'R01.1-Duration R02.1-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_07(self):
        """R01.2-Duration, R02.1-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(1439, 9)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (1439, 9)), ('int', 0), 'R01.2-Duration R02.1-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_08(self):
        """R01.1-Duration, R02.2-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(0, 719)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (0, 719)), ('int', 2000), 'R01.1-Duration R02.2-Duration R04.1-Fee R05.1-Fee+ R07.1-ROOT')

    def test_09(self):
        """R01.3-Duration, R02.1-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(0, 0)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (0, 0)), ('int', 0), 'R01.3-Duration R02.1-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_10(self):
        """R01.1-Duration, R02.2-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(0, 30)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (0, 30)), ('int', 150), 'R01.1-Duration R02.2-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_11(self):
        """R01.2-Duration, R02.2-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(1438, 29)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (1438, 29)), ('int', 300), 'R01.2-Duration R02.2-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_12(self):
        """R01.1-Duration, R02.2-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(0, 31)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (0, 31)), ('int', 300), 'R01.1-Duration R02.2-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_13(self):
        """R01.2-Duration, R02.1-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(1438, 0)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (1438, 0)), ('int', 0), 'R01.2-Duration R02.1-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')

    def test_14(self):
        """R01.2-Duration, R02.2-Duration, R04.1-Fee, R05.1-Fee, R07.1-ROOT: fee_cents(billable_minutes)(1439, 29)"""
        self.assertEqual(seen(lambda *a: fee.fee_cents(duration.billable_minutes(*a)), (1439, 29)), ('int', 150), 'R01.2-Duration R02.2-Duration R04.1-Fee R05.1-Fee R07.1-ROOT')
