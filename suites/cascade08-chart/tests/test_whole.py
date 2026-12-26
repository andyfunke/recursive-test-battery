"""From the specification, by key@revision:
R01.1-Scale cascade08-chart:10042003000000000000@2116e818df6ca9d2e3919d23c083397a347494c334b5ed8b9ea4de23e5fe2262
R02.1-Scale cascade08-chart:10042004000000000000@2fed45052eee86d1b487b44810be15fb85fbd915be7bead0bc87c5dba89c1b0f
R06.1-Bar cascade08-chart:10042008000000000000@208af7b686784dee374853714b8f7551458793957f1efe9853d2de0e8660618d
R07.1-Bar cascade08-chart:10042009000000000000@e4e771f3b5c4ce0d0a2b9514987fdcb649d9c813bd7c6a58492c00a12577aaea
R08.1-Bar cascade08-chart:1004200a000000000000@cd528e65bef8b3c113918e4a5c052885cd14f6abc6f937ea881963332f30c1d6
R03.1-Sample cascade08-chart:10042005000000000000@916abe7ac166358b479930bc671035c9be5408b6022f70ff00b82eaf9b5bc771
R04.1-Sample cascade08-chart:10042006000000000000@122ec141dfafa11d5bd754a6c46d7e80a052a028590a9b730f6864d49763cbae
R05.1-Sample cascade08-chart:10042007000000000000@7fed2b40fc3491aa6b4e3228b00629f7a85bff7c583c39ccb2d41f453232d753
R09.1-Canvas cascade08-chart:1004200b000000000000@c2d158eaab7b0a42a540d697bc26d56c75b81fc4356166a0c30a31d3b7e9063a
R10.1-Canvas cascade08-chart:1004200c000000000000@963a576aece1ceb05df30ae4bc8ef7be7a53c47d34306ec6df044e589169dcce
R11.1-ROOT cascade08-chart:1004200d000000000000@ec43f260f3151c127e42257ba4bc43c7300e541eaf788e943e4a53ef1cb5aed7
"""
import unittest
import importlib
import bar
import canvas
import sample
import scale


def seen(call, given, refusal=None):
    try:
        value = call(*given)
    except Exception as error:
        names = [c.__name__ for c in type(error).__mro__]
        return 'refuses', refusal if refusal in names else names[0]
    return type(value).__name__, value


class Whole(unittest.TestCase):
    def setUp(self):
        importlib.reload(bar)
        importlib.reload(canvas)
        importlib.reload(sample)
        importlib.reload(scale)

    def test_01(self):
        """R11.1-ROOT: top(height)(50, 100)"""
        self.assertEqual(seen(lambda *a: canvas.top(bar.height(*a)), (50, 100)), ('int', 60))

    def test_02(self):
        """R11.1-ROOT: top(height)(50, 200)"""
        self.assertEqual(seen(lambda *a: canvas.top(bar.height(*a)), (50, 200)), ('int', 85))

    def test_03(self):
        """R11.1-ROOT: top(height)(100, 200)"""
        self.assertEqual(seen(lambda *a: canvas.top(bar.height(*a)), (100, 200)), ('int', 60))

    def test_04(self):
        """R08.1-Bar, R10.1-Canvas, R11.1-ROOT: top(height)(1, 100)"""
        self.assertEqual(seen(lambda *a: canvas.top(bar.height(*a)), (1, 100)), ('int', 109), 'R08.1-Bar+ R10.1-Canvas R11.1-ROOT')

    def test_05(self):
        """R08.1-Bar, R10.1-Canvas, R11.1-ROOT: top(height)(100, 100)"""
        self.assertEqual(seen(lambda *a: canvas.top(bar.height(*a)), (100, 100)), ('int', 10), 'R08.1-Bar R10.1-Canvas R11.1-ROOT')
