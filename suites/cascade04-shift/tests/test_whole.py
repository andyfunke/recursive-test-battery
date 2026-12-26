"""From the specification, by key@revision:
R05.1-Breaks cascade04-shift:10042007000000000000@1a4e52e3e11c92bd09321cf0d6e94ac71a3bc71fe8f9c6afeda1fc68004d27c0
R06.1-Breaks cascade04-shift:10042008000000000000@8ba0e4c0eec4c8ca5c01d6442697f6c4c76283b305664b9c48fb6d259c7ad223
R07.1-Breaks cascade04-shift:10042009000000000000@bb823f8483d1264395d6c38d38235877a04a3f6b9a4fbb92316ba739139a56d1
R08.1-Breaks cascade04-shift:1004200a000000000000@7a4fb6f99b167ef5dc283d25b03343b9ad135e9ff76acabe10cd8720775bf243
R09.1-Blocks cascade04-shift:1004200b000000000000@714367e65c62f78358e226c454d31c8c8fe92e2c72ea23792961c9a28ab1510b
R10.1-Blocks cascade04-shift:1004200c000000000000@2e12fe9f0ddbc700aefce89e8a8f66fd901ca87816b21f1af66695447570e9bf
R01.1-Clock cascade04-shift:10042003000000000000@8c721fa91522e4309ed01fe7456c8e59a2e8e32164d8d27bbd99fc9c2a40bc1b
R02.1-Clock cascade04-shift:10042004000000000000@cee646127da187ea11bebd9e86aa6d9240150340dd5b40fb3328d9ce71e30d1c
R03.1-Clock cascade04-shift:10042005000000000000@d630e496e495745d26deb2fd0773e0557b83b08301d6662259cab814199dcd44
R04.1-Clock cascade04-shift:10042006000000000000@7dc0edf6c528c9da080f958eada2ded69b994a664018b07d274f1407db71bc11
R11.1-ROOT cascade04-shift:1004200d000000000000@17e3f3b4b860c9ad64334117ed878535650ab28b2e4746721a73d6690ecee024
"""
import unittest
import importlib
import blocks
import breaks
import clock


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(blocks)
        importlib.reload(breaks)
        importlib.reload(clock)

    def test_01(self):
        """R11.1-ROOT: quarters(net)(20, 4)"""
        self.assertEqual(seen(lambda *a: blocks.quarters(breaks.net(*a)), (20, 4)), ('int', 2))

    def test_02(self):
        """R11.1-ROOT: quarters(net)(30, 14)"""
        self.assertEqual(seen(lambda *a: blocks.quarters(breaks.net(*a)), (30, 14)), ('int', 2))

    def test_03(self):
        """R11.1-ROOT: quarters(net)(30, 15)"""
        self.assertEqual(seen(lambda *a: blocks.quarters(breaks.net(*a)), (30, 15)), ('int', 1))

    def test_04(self):
        """R08.1-Breaks, R10.1-Blocks, R11.1-ROOT: quarters(net)(719, 7)"""
        self.assertEqual(seen(lambda *a: blocks.quarters(breaks.net(*a)), (719, 7)), ('int', 48), 'R08.1-Breaks R10.1-Blocks R11.1-ROOT')

    def test_05(self):
        """R08.1-Breaks, R10.1-Blocks, R11.1-ROOT: quarters(net)(0, 0)"""
        self.assertEqual(seen(lambda *a: blocks.quarters(breaks.net(*a)), (0, 0)), ('int', 0), 'R08.1-Breaks R10.1-Blocks R11.1-ROOT')
