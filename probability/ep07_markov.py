"""07 马尔可夫链：输入法怎么猜到你下一个词？"""

from adler import kit as K
from adler.core import Arrow, Card, Counter, Custom, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, chip_hits, neon_acc

ACC = neon_acc(7, "#4C7A3D")
REFS = [BOOK, "Hayes (2013). First links in the Markov chain. American Scientist."]
CANDS = [(2, "回家", 0.42), (3, "了", 0.31), (4, "吃饭", 0.18)]

CHIPS = [(5, 0), (6, 1), (7, 0), (8, 2), (9, 0), (10, 1)]      # 押注多少大致对应候选概率 42/31/18（示意）


def build():
    shots = [
        ask("输入法 怎么|【猜中】 你？", [
            Custom(A.chain, x=540, y=900, at=0, enter="none", words=[(1, "今天"), (3, "天气"), (5, "真好")], hi_last=True),
        ], hits=[(1, "wood_low", 0.6, "今天"), (3, "wood_low", 0.6, "天气"), (5, "ding", 0.8, "真好")],
            note="钩子：输入法连续联想"),
        Shot(4, "猜猜下一个词|输入法也在猜", "互动下注", [
            Custom(A.chain, x=540, y=470, at=0, enter="none", words=[(0, "下班")]),
            Custom(A.bet, x=540, y=950, at=0, enter="none", zones=["回家", "了", "吃饭"], b0=2, chips=CHIPS, close=12),
        ], hits=[(0, "wood_low", 0.7, "下班")] + chip_hits(CHIPS) + [(12, "kick", 0.9, "封盘")], flashes=[12],
            shake=[(12, 12.0)], punch=0.02, note="下注下一个词（筹码多少按候选概率示意）"),
        Shot(2, "它只看了|你上一个词", "互动小游戏", [
            Custom(A.chain, x=540, y=640, at=0, enter="none", words=[(-9, "下班"), (0, "回家")], hi_last=True),
            Pops("只 看 【上一个】", 540, 1000, 90, at=2, step=1),
        ], text_beat=0, hits=[(0, "ding", 0.9, "回家")], note="揭晓"),
        drop("马尔可夫链", "Markov Chain", "下一步只看|现在这一步", "状态 跳转 概率", size=170),
        Shot(4, "今天晴，明天多半还晴|只看今天就能猜", "机制示意", [
            Card("晴", 300, 760, 110, at=0, fill=K.GOLD, color=K.PAPER, sfx="wood_low"),
            Card("雨", 780, 760, 110, at=1, fill=A.RAIN, color=K.PAPER, sfx="wood_low"),
            Arrow((380, 660), (700, 660), at=4, bend=-0.3, color=K.INK2, width=9),
            Label("20%", 540, 540, 40, at=4, fill=K.INK2, sfx="wood_high"),
            Arrow((700, 860), (380, 860), at=6, bend=-0.3, color=K.INK2, width=9),
            Label("40%", 540, 980, 40, at=6, fill=K.INK2, sfx="wood_high"),
            Label("晴→晴 80%", 300, 1120, 40, at=9, fill=K.GOLD, sfx="ding"),
            Label("雨→雨 60%", 780, 1120, 40, at=11, fill=A.RAIN, sfx="ding"),
        ], note="两状态天气链，概率为示意"),
        quote("只看 【现在】|就能 猜 下一步"),
        Shot(4, "1913年马尔可夫|手数了普希金长诗的字母", "研究证据 · Hayes 2013", [
            Counter(0, 20000, 540, 560, 190, at=0, land=4, sub="个俄文字母（纸笔统计）"),
            Icon("book", 380, 920, 170, color=ACC, at=6, sfx="wood_low"),
            Label("《叶甫盖尼·奥涅金》", 680, 920, 42, at=8, fill=ACC, sfx="wood_high"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：马尔可夫 1913"),
        Shot(4, "元音后面再接元音|只有约13%", "研究证据 · Hayes 2013", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=760, h=420, vmax=100, fmt="{:.0f}%",
                   items=[("元音→元音", 12.8, K.RED, 2), ("辅音→元音", 66.3, K.GREEN, 6)]),
        ], hits=[(2, "rim", 0.9, "13%"), (6, "ding", 0.9, "66%")], research=True,
            note="由 Hayes 2013 计数换算：1104/8638≈12.8%，7534/11362≈66.3%"),
        Shot(4, "上一个字母|就改变了下一个的概率", "研究证据 · Hayes 2013", [
            Counter(0, 8638, 330, 640, 120, at=0, land=4, sub="个元音"),
            Counter(0, 11362, 750, 640, 120, at=4, land=8, sub="个辅音"),
            Label("字母不是独立的", 540, 1000, 48, at=10, fill=ACC, sfx="rim"),
        ], research=True, note="最早的语言概率模型"),
        slam("跳转", "从 这一步|【跳到】 下一步", "每一步之间|都有跳转概率", size=220),
        Shot(4, "常见质疑：只看上一个词？|长句子就前言不搭后语", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Custom(A.chain, x=540, y=700, at=0, enter="none", size=50, gap=40,
                   words=[(2, "我"), (3, "昨天"), (4, "去"), (5, "北京"), (6, "那里")]),
            Label("得记住很远的词 → 大模型", 540, 980, 44, at=10, fill=ACC, sfx="ding"),
        ], note="边界：一阶马尔可夫链记不住长距离上下文"),
        tip("打开输入法|连点第一个候选词", "连点 【第一个】|看它 说 啥", 100),
        end_shot(REFS, "08 大语言模型：AI为什么一本正经地胡说？"),
    ]
    return episode(7, "markov", "马尔可夫链", "输入法怎么猜到你下一个词？", ACC, shots, REFS,
                   "输入法怎么|【猜中】你？",
                   ["对应原书第十八章“马尔可夫链”；输入法候选概率与晴雨链概率均为示意。",
                    "Hayes (2013, American Scientist)：马尔可夫 1913 年统计《叶甫盖尼·奥涅金》前 20,000 个字母，元音 8,638、辅音 11,362；元音→元音约 12.8%，辅音→元音约 66.3%（由计数换算）。"],
                   "#输入法")
