"""03 相对风险：新闻说风险翻倍，到底该不该慌？"""

from adler import kit as K
from adler.core import Card, Counter, Custom, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, neon_acc

ACC = neon_acc(3, "#7A5BA6")
REFS = [BOOK, "Gigerenzer et al. (2007). Helping doctors and patients make sense of health statistics. PSPI.",
        "Furedi (1999). The public health implications of the 1995 ‘pill scare’. Human Reproduction Update."]
OPTS = ["风险+100%", "7000人里多1人"]


def build():
    shots = [
        ask("风险 【翻倍】！", [
            Custom(A.phone_screen, x=540, y=900, at=0, enter="pop", title="热点新闻",
                   lines=[(2, "某药：血栓风险翻倍！", True), (4, "已有人连夜停药……", False)]),
        ], hits=[(2, "rim", 0.9, "新闻"), (4, "wood_high", 0.7, "停药")], note="钩子：手机推送“风险翻倍”"),
        Shot(4, "3秒内选：|哪句话更吓人？", "互动小游戏", [
            Custom(A.countdown, x=540, y=470, at=0, enter="none"),
            Custom(A.options, x=540, y=880, at=0, enter="none", items=OPTS, b0=1, w=420, size=56,
                   colors=[K.RED, K.GREEN], right=0),
            Pops("哪句 更 【吓人】？", 540, 1170, 70, at=8, step=1),
        ], hits=[(0, "wood_high", 0.9, "3"), (2, "wood_high", 0.9, "2"), (4, "rim", 1.0, "1"), (6, "kick", 0.9, "时间到")],
            flashes=[6], shake=[(6, 12.0)], punch=0.025, note="二选一"),
        Shot(2, "其实两句|说的是同一件事", "互动小游戏", [
            Custom(A.options, x=540, y=880, at=0, enter="none", items=OPTS, b0=-20, w=420, size=56,
                   colors=[K.RED, K.GREEN]),
            Pops("两句 是 【同一件事】", 540, 520, 84, at=1, step=1),
        ], text_beat=0, note="揭晓：同一组数字的两种说法"),
        drop("相对风险", "Relative Risk", "同一个数字|换种说法就换了心情", "相对 绝对 基数", size=190),
        Shot(4, "“翻倍”听着吓人|多出来的却只有一点点", "机制示意", [
            Custom(A.bars, x=540, y=800, at=0, enter="none", w=760, h=460, vmax=100,
                   items=[("相对风险", 100, K.RED, 2, "+100%"), ("绝对风险", 0.6, K.GREEN, 8, "+0.014%")]),
        ], hits=[(2, "rim", 1.0, "+100%"), (8, "ding", 0.9, "+0.014%")], note="相对 vs 绝对（柱高示意）"),
        quote("先问：|从 几个|变成 【几个】？"),
        Shot(4, "1995年英国发警告：|某类避孕药血栓风险翻倍", "研究证据 · Gigerenzer 2007", [
            Counter(0, 19, 540, 560, 200, at=0, land=4, suffix="万", sub="封警告信发给医生和药剂师"),
            Icon("megaphone", 300, 960, 150, color=K.RED, at=6, sfx="wood_low"),
            Label("风险增加 100%", 640, 960, 48, at=8, fill=K.RED, sfx="rim"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：1995 年英国避孕药恐慌"),
        Shot(4, "换成人数：每7000人里|从1个变成2个", "研究证据 · Gigerenzer 2007", [
            Card("第二代药|7000 人里 1 人", 300, 700, 48, at=0, rot=-3, sfx="wood_low"),
            Card("第三代药|7000 人里 2 人", 780, 700, 48, at=4, rot=3, fill=K.RED, color=K.PAPER, sfx="rim"),
            Label("多出 1/7000", 540, 1000, 52, at=8, fill=K.GREEN, sfx="ding"),
        ], research=True, note="Gigerenzer 的人数换算"),
        Shot(4, "很多人停药|次年估计多了1.3万例流产", "研究证据 · Furedi 1999", [
            Counter(0, 13000, 540, 600, 180, at=0, land=4, sub="例额外流产（估计）"),
            Label("英格兰和威尔士", 540, 940, 44, at=6, fill=K.INK2, sfx="wood_high"),
            Label("怀孕本身的血栓风险更高", 540, 1060, 44, at=10, fill=K.RED, sfx="rim"),
        ], research=True, note="Furedi 1999 估计约 13,000 例额外流产"),
        slam("基数", "先问 【基数】", "翻倍之前|先看原来有多少", size=220),
        Shot(4, "常见质疑：相对风险没用？|基数大时，小比例也是很多人", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Pops("1% × 1亿人|= 【100万】 人", 540, 760, 84, at=2, step=1),
        ], note="边界：人群很大时相对风险同样重要"),
        tip("听到翻倍|先问从几个到几个", "从 几个|到 【几个】？", 130),
        end_shot(REFS, "04 大数定律：连着5次反面，下次该正面了？"),
    ]
    return episode(3, "risk", "相对风险", "新闻说风险翻倍，到底该不该慌？", ACC, shots, REFS,
                   "风险翻倍|到底该不该【慌】？",
                   ["“数据的表达”对应原书第三章；新闻推送为情境演绎，相对/绝对风险柱高为示意。",
                    "1995 年英国 CSM 警告第三代口服避孕药血栓风险“翻倍”，Dear Doctor 信发给约 19 万名医生和药剂师；“7000 人中 1 人→2 人”是 Gigerenzer 等 (2007) 的换算。",
                    "Furedi (1999) 估计次年英格兰和威尔士多出约 13,000 例流产（估计值）。",
                    "反面：人群很大时，小的相对风险也对应大量人数。"],
                   "#数据")
