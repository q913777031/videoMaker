"""05 相关不等于因果：爱吃巧克力的国家，诺贝尔奖更多？"""

import random

from adler import kit as K
from adler.core import Arrow, Card, Counter, Custom, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, chip_hits, neon_acc

ACC = neon_acc(5, "#8A5A3C")
REFS = [BOOK, "Messerli (2012). Chocolate consumption, cognitive function, and Nobel laureates. NEJM.",
        "Maurage, Heeren & Pesenti (2013). Does chocolate consumption really boost Nobel award chances? J. Nutrition."]

_r = random.Random(5)
PTS = sorted((x, max(0.03, min(0.97, 0.08 + 0.8 * x + _r.gauss(0, 0.11)))) for x in (_r.random() for _ in range(23)))


def _choc(c, g, t, d):
    A.chocolate(c, 0, 0, 260, 1, -8)

CHIPS = [(4, 0), (5, 1), (6, 0)]


def build():
    shots = [
        ask("多吃 巧克力|拿 【诺贝尔奖】？", [
            Custom(_choc, x=330, y=930, at=0, enter="pop"),
            Icon("trophy", 760, 930, 260, color=K.GOLD, at=4, sfx="ding"),
            Spark(760, 930, at=4),
        ], note="钩子：巧克力与奖杯"),
        Shot(4, "国家越爱吃巧克力|诺奖得主越多", "互动小游戏", [
            Custom(A.scatter, x=540, y=780, at=0, enter="fade", pts=PTS, b0=0, per=0.35, line=10,
                   labels=("人均巧克力 →", "↑ 每千万人诺奖数")),
            Label("真的有关！", 540, 1170, 48, at=12, fill=K.RED, sfx="rim"),
        ], hits=[(0, "wood_low", 0.6, "点"), (4, "wood_low", 0.6, "点"), (8, "wood_low", 0.6, "点"),
                 (10, "rim", 0.9, "趋势线")], punch=0.02, note="23 国散点（位置示意）"),
        Shot(2, "那多吃巧克力|就能变聪明吗？", "互动下注", [
            Pops("真是 巧克力 的 【功劳】？", 540, 470, 76, at=0, step=1),
            Custom(A.bet, x=540, y=950, at=0, enter="none", zones=["巧克力|立功", "另有|原因"], b0=2, chips=CHIPS,
                   sign_text="看到最后开奖"),
        ], text_beat=0, hits=[(0, "tom", 0.8, "开盘")] + chip_hits(CHIPS), punch=0.025, note="下注：巧克力立功还是另有原因"),
        drop("相关≠因果", "Correlation ≠ Causation", "一起变化|不代表谁导致谁", "第三方 反向 巧合", size=150),
        Shot(4, "背后可能藏着第三个原因：|国家更富裕", "机制示意", [
            Card("国家富裕", 540, 470, 60, at=0, fill=K.GOLD, color=K.PAPER, sfx="kick"),
            Arrow((470, 540), (300, 760), at=2, color=K.INK2, width=9),
            Card("巧克力吃得多", 300, 830, 48, at=3, sfx="wood_high"),
            Arrow((610, 540), (780, 760), at=4, color=K.INK2, width=9),
            Card("科研投入多", 780, 830, 48, at=5, sfx="wood_high"),
            Arrow((780, 900), (780, 1060), at=6, color=K.INK2, width=9),
            Card("诺奖多", 780, 1120, 48, at=7, fill=K.GREEN, color=K.PAPER, sfx="wood_low"),
            Arrow((400, 900), (690, 1110), at=10, color=K.RED, width=8, dash=(16, 10)),
            Icon("cross", 545, 1010, 100, color=K.RED, at=12, sfx="rim"),
        ], note="混杂变量：富裕同时推高两者（示意）"),
        quote("夏天 冰淇淋 卖得多|溺水 也 【多】", [
            Icon("sun", 860, 1130, 130, color=K.GOLD, at=8, sfx="wood_high"),
        ], note="经典教学例子：第三方是天气"),
        Shot(4, "2012年顶级医学期刊|真的发了这张图", "研究证据 · Messerli 2012", [
            Counter(0, 23, 540, 560, 220, at=0, land=4, sub="个国家"),
            Label("《新英格兰医学杂志》", 540, 900, 46, at=6, fill=ACC, sfx="wood_high"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：NEJM 2012"),
        Shot(4, "相关系数高达0.79|作者也提到可能是反向因果", "研究证据 · Messerli 2012", [
            Counter(0, 0.79, 540, 600, 220, at=0, land=4, fmt="{:.2f}", sub="相关系数 r"),
            Label("聪明人更爱吃巧克力？", 540, 960, 46, at=8, fill=K.INK2, sfx="wood_high"),
        ], research=True, note="r = 0.791（二手报道一致）"),
        Shot(4, "有人照样算了宜家门店：|相关系数0.82", "研究证据 · Maurage 2013", [
            Counter(0, 0.82, 540, 600, 220, at=0, land=4, fmt="{:.2f}", sub="人均宜家门店 × 诺奖"),
            Label("更可能的原因：国家财富", 540, 960, 46, at=8, fill=K.GOLD, sfx="ding"),
        ], research=True, note="Maurage 等 2013 的反驳"),
        slam("第三方", "先找 【第三个】 原因", "一起变的背后|常有第三个原因", size=200),
        Shot(4, "常见质疑：那怎么判断因果？|随机分组对照实验", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Card("随机分两组", 540, 640, 56, at=2, fill=ACC, color=K.PAPER, sfx="wood_high"),
            Label("一组吃，一组不吃", 540, 830, 44, at=4, fill=K.INK2, sfx="wood_low"),
            Label("第三方被随机抵消", 540, 960, 44, at=8, fill=K.GREEN, sfx="ding"),
        ], note="边界：随机对照试验更能判断因果"),
        tip("看到“有关”|先找第三个原因", "有关 ≠ 【导致】", 120),
        end_shot(REFS, "06 均值回归：为什么夸完就退步？"),
    ]
    return episode(5, "cause", "相关不等于因果", "爱吃巧克力的国家，诺贝尔奖更多？", ACC, shots, REFS,
                   "多吃巧克力|拿【诺贝尔奖】？",
                   ["“从前因到后果”“爬上因果阶梯”对应原书第十、十一章；散点位置、因果图为示意；冰淇淋与溺水为经典教学例子。",
                    "Messerli (2012, NEJM)：23 国人均巧克力消费与每千万人口诺奖数 r = 0.791（数字据多家二手报道）。",
                    "Maurage 等 (2013, J Nutr)：人均宜家门店数与诺奖 r = 0.82，更可能的解释是国家财富。"],
                   "#因果")
