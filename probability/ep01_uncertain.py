"""01 概率：降水概率 70%，没下雨，就是天气预报错了吗？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, chip_hits, drop, episode, quote, slam, tip, neon_acc

ACC = neon_acc(1, "#3E7CB1")
REFS = [BOOK, "Gigerenzer et al. (2005). “A 30% chance of rain tomorrow”. Risk Analysis.",
        "Murphy & Winkler (1977). Reliability of subjective probability forecasts. Applied Statistics."]


def _days(c, g, t, d):
    """10 张“同样天气的日子”卡片：第 0–9 拍各翻开一张（7 雨 3 晴），第 12 拍框出 7 张雨天。"""
    rain = [1, 1, 0, 1, 1, 1, 0, 1, 0, 1]
    for i, r in enumerate(rain):
        x = (i % 5 - 2) * 170
        y = (i // 5 - 0.5) * 230
        k = A.clamp01(g.since(i * 0.8) / 0.3)
        if k <= 0:
            continue
        with K.at(c, x, y, (-3, 2, -1, 3, -2)[i % 5], 0.6 + 0.4 * A.ease_out(k)):
            K.card(c, 0, 0, 150, 200, K.PAPER, k, r=20)
            if r:
                K.icon(c, "cloud", 0, -20, 100, "#8FA3B5", k, 0.5)
                K.text(c, "雨", 0, 62, 40, "serif_black", A.RAIN, k)
            else:
                K.icon(c, "sun", 0, -20, 90, K.GOLD, k, 0.5)
                K.text(c, "晴", 0, 62, 40, "serif_black", K.GOLD, k)
    if g.since(12) >= 0:
        K.pill(c, 0, 330, "10 次里约 7 次下雨", 46, K.RED, K.PAPER, A.clamp01(g.since(12) / 0.3))

CHIPS1 = [(3, 0), (4, 1), (5, 0), (6, 0)]


def build():
    shots = [
        Shot(2, "", "互动提问", [
            Pops("明天 降水 概率 【70%】", 540, 450, 84, at=0, step=1),
            Custom(A.weather, x=540, y=850, at=0, enter="pop", flip=4, stamp=6),
            Spark(540, 780, at=4, colors=[K.GOLD, K.PAPER], sfx="wood_high"),
            Label("结果：没下雨", 540, 1235, 46, at=4, fill=K.RED),
        ], hits=[(0, "kick", 0.7, "开场"), (6, "rim", 1.0, "盖章：报错了？")], punch=0.025, flashes=[0],
            shake=[(6, 10.0)], note="钩子：70% 却是晴天，预报错了吗"),
        Shot(2, "看到最后|你会读懂这个70%", "互动下注", [
            Pops("你 押 【哪个】？", 540, 470, 96, at=0, step=1),
            Custom(A.bet, x=540, y=950, at=0, enter="none", zones=["预报|错了", "预报|没错"], b0=1,
                   chips=CHIPS1, sign_text="看到最后开奖"),
        ], text_beat=0, hits=[(0, "tom", 0.8, "开盘")] + chip_hits(CHIPS1), punch=0.025,
            note="下注：预报错了还是没错，许诺结尾揭晓 70% 的真正含义"),
        Shot(4, "早上出门|伞带还是不带？", "生活情境", [
            Icon("door", 250, 900, 360, color=ACC, at=0, enter="fade"),
            Fig(560, A.GROUND_Y, 320, at=0, pose="stand", mood="worried", hair="short", sfx="wood_low",
                moves=[(12, dict(pose="shrug", mood="flat"))]),
            Bubble("带伞吗？", 720, 700, 44, at=2, think=True, sfx="wood_high"),
            Custom(lambda c, g, t, d: A.umbrella(c, 0, 0, 200), x=850, y=920, at=3, enter="pop", sfx="pop"),
            Card("上次说70%|白带了一天伞", 290, 470, 42, at=8, rot=-4, sfx="wood_low"),
            Card("上次说30%|淋成落汤鸡", 790, 470, 42, at=10, rot=3, sfx="wood_low"),
        ], hits=[(12, "rim", 0.8, "耸肩")], draw=A.ground, note="出门前犹豫带不带伞，想起两次“预报不准”"),
        drop("概率", "Probability", "概率说的不是这一次|而是很多次", "很多次 频率 不确定", size=220),
        Shot(4, "同样的天气出现10次|大约有7次会下雨", "机制示意", [
            Custom(_days, x=540, y=760, at=0, enter="none"),
        ], hits=[(0, "wood_low", 0.6, "翻牌"), (2, "wood_low", 0.6, "翻牌"), (4, "wood_low", 0.6, "翻牌"),
                 (6, "wood_low", 0.6, "翻牌"), (12, "ding", 0.9, "七成下雨")], note="10 个同样的日子：7 雨 3 晴（示意）"),
        quote("一次 没下雨|不等于 【报错】", [
            Icon("sun", 860, 1120, 120, color=K.GOLD, at=6, sfx="wood_high"),
        ], note="金句：单次结果不能判对错"),
        Shot(4, "科学家真的问过：|70%到底是什么意思？", "研究证据 · Gigerenzer 2005", [
            Counter(0, 750, 540, 560, 200, at=0, land=4, sub="位街头路人"),
            Label("纽约", 300, 900, 44, at=6, sfx="wood_high"), Label("阿姆斯特丹", 540, 900, 44, at=7),
            Label("柏林", 780, 900, 44, at=8, sfx="wood_high"), Label("米兰", 420, 1010, 44, at=9),
            Label("雅典", 660, 1010, 44, at=10, sfx="wood_high"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：5 城 750 人"),
        Shot(4, "纽约约2/3答对|欧洲四城只有1/5到1/3", "研究证据 · Gigerenzer 2005", [
            Card("30%的时间？|30%的地区？|30%的日子？", 540, 470, 40, at=0, rot=-2, sfx="wood_low"),
            Custom(A.bars, x=540, y=900, at=0, enter="none", w=640, h=360, vmax=100,
                   items=[("纽约", 67, K.GREEN, 4, "约2/3"), ("欧洲四城", 33, K.RED, 8, "1/5~1/3")]),
        ], hits=[(4, "ding", 0.8, "纽约"), (8, "rim", 0.9, "欧洲")], research=True,
            note="正确答案是“30%的日子”；欧洲四城的柱高取上限示意"),
        Shot(4, "好预报员说70%的日子|真的约七成下了雨", "研究证据 · Murphy & Winkler 1977", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=820, h=420, vmax=100, fmt="{:.0f}%",
                   items=[("说30%", 30, "#8FA3B5", 2), ("说50%", 50, "#8FA3B5", 4), ("说70%", 70, ACC, 6),
                          ("说90%", 90, ACC, 8)]),
            Label("实际下雨的比例（示意）", 540, 470, 38, at=0, fill=K.INK2),
            Spark(540 + 102, 620, at=6, sfx="ding"),
        ], hits=[(2, "wood_low", 0.6, "柱"), (4, "wood_low", 0.6, "柱"), (8, "wood_high", 0.7, "柱")], research=True,
            note="Murphy & Winkler 1977：预报员的降水概率校准良好；柱高为示意"),
        slam("校准", "说 七成|就 下 【七成】", "好预报的标准|叫【校准】"),
        Shot(4, "常见质疑：那它永远不会错？|看长期：七成说法要真下七成", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Bubble("说70%，下不下都不算错？", 540, 640, 44, at=2, sfx="wood_high"),
            Icon("clock", 300, 930, 140, color=ACC, at=6, sfx="wood_low"),
            Label("100 个“70%”的日子", 620, 900, 42, at=6, fill=ACC),
            Label("只下了 30 天 → 就是报错", 620, 1010, 42, at=10, fill=K.RED, sfx="rim"),
        ], note="边界：概率预报可以被长期检验"),
        tip("看到概率|想想十次里几次", "十次 里|【几次】？", 130),
        end_shot(REFS, "02 贝叶斯：体检查出阳性，真得病了吗？"),
    ]
    return episode(1, "probability", "概率", "降水概率70%没下雨，是预报错了吗？", ACC, shots, REFS,
                   "70%没下雨|是【预报错了】？",
                   ["“不确定的世界”对应原书第一章；天气卡片、出门带伞为生活情境，10 天卡片为示意。",
                    "Gigerenzer 等 (2005, Risk Analysis)：5 城 750 人；纽约约 2/3 选“30% 的日子”，欧洲四城只有 1/5 到 1/3（逐城数字只在原文图中，柱高为示意）。",
                    "Murphy & Winkler (1977)：预报员的主观降水概率校准良好；校准柱为示意数值。",
                    "反面：后续研究发现大降水量时预报偏高；商业电视台有“湿偏差”说法（未逐一核验，片中未上屏）。"])
