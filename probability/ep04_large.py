"""04 大数定律：连着 5 次反面，下一次该出正面了吗？"""

from adler import kit as K
from adler.core import Card, Counter, Custom, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, neon_acc

ACC = neon_acc(4, "#D08B2E")
REFS = [BOOK, "Croson & Sundali (2005). The gambler's fallacy and the hot hand. J. Risk and Uncertainty."]
OPTS = ["正面", "反面", "一样"]


def build():
    shots = [
        ask("连抛 5次|全是 【反面】", [
            Custom(A.coins, x=540, y=930, at=0, enter="none", seq="反反反反反", b0=1, step=1, s=150),
        ], note="钩子：5 枚硬币全是反面", y=480),
        Shot(4, "第6次，你押哪个？", "互动小游戏", [
            Custom(A.countdown, x=540, y=470, at=0, enter="none"),
            Custom(A.options, x=540, y=880, at=0, enter="none", items=OPTS, b0=1, right=2),
            Pops("下一次 押 【哪个】？", 540, 1170, 70, at=8, step=1),
        ], hits=[(0, "wood_high", 0.9, "3"), (2, "wood_high", 0.9, "2"), (4, "rim", 1.0, "1"), (6, "kick", 0.9, "时间到")],
            flashes=[6], shake=[(6, 12.0)], punch=0.025, note="三选一"),
        Shot(2, "正反还是各一半|但多数人会押正", "互动小游戏", [
            Custom(A.options, x=540, y=880, at=0, enter="none", items=OPTS, b0=-20, right=2, pick=1),
            Pops("还是 【50%】", 540, 520, 96, at=2, step=1),
        ], text_beat=0, hits=[(1, "ding", 0.9, "揭晓")], note="揭晓：仍是一半"),
        drop("大数定律", "Law of Large Numbers", "规律藏在很多次里|不在下一次", "独立 大量 稳定", size=190),
        Shot(4, "抛得越多次|正面比例越接近一半", "机制示意", [
            Custom(A.freq_curve, x=540, y=780, at=0, enter="fade", b0=0, b1=12, n=1000, seed=11),
            Label("前几次乱跳", 330, 1150, 42, at=3, fill=K.RED, sfx="wood_high"),
            Label("越抛越稳", 760, 1150, 42, at=12, fill=K.GREEN, sfx="ding"),
        ], hits=[(0, "wood_low", 0.6, "开始抛")], note="模拟 1000 次抛硬币（伪随机，示意）"),
        quote("硬币|没有 【记忆】", [
            Custom(lambda c, g, t, d: A.coin(c, 0, 0, 160, "反"), x=860, y=1120, at=6, enter="pop", sfx="wood_high"),
        ]),
        Shot(4, "相传1913年蒙特卡洛|轮盘连开26次黑", "传说 · 蒙特卡洛赌场", [
            Counter(0, 26, 540, 560, 220, at=0, land=4, sub="次黑（相传）"),
            Pops("押 红！|再 押 【红】！", 540, 960, 80, at=6, step=2),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：只作传说讲，不报概率"),
        Shot(4, "科学家真的看了|赌场18小时监控录像", "研究证据 · Croson & Sundali 2005", [
            Counter(0, 24131, 540, 560, 170, at=0, land=4, sub="注轮盘下注"),
            Label("139 名玩家", 380, 900, 46, at=6, fill=ACC, sfx="wood_high"),
            Label("904 次转盘", 700, 900, 46, at=8, fill=ACC, sfx="wood_high"),
        ], research=True, note="Reno 一家赌场一张轮盘桌"),
        Shot(4, "同色连出6次以上|85%的注押“该反过来了”", "研究证据 · Croson & Sundali 2005", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=760, h=420, vmax=100, ref=50, ref_label="50%",
                   items=[("连出1~4次后", 48, K.INK3, 2), ("连出6次以上", 85, K.RED, 6)]),
        ], hits=[(2, "wood_low", 0.7, "48%"), (6, "rim", 1.0, "85%")], research=True, note="押反方向的比例"),
        slam("独立", "每次 都是 【重新开始】", "上一次|不影响下一次", size=220),
        Shot(4, "常见质疑：抽卡有保底呢？|那就不是独立事件了", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Card("保底机制", 330, 720, 56, at=2, rot=-3, fill=ACC, color=K.PAPER, sfx="wood_high"),
            Label("概率被设计成会变", 720, 720, 44, at=4, fill=K.RED, sfx="rim"),
            Label("先分清：独立？还是有记忆？", 540, 980, 44, at=8, fill=K.GREEN, sfx="ding"),
        ], note="边界：有保底/不放回抽样时不独立"),
        tip("下注之前问一句|上一次会影响吗？", "上一次|影响 【下一次】 吗？", 100),
        end_shot(REFS, "05 相关≠因果：爱吃巧克力的国家，诺奖更多？"),
    ]
    return episode(4, "large", "大数定律", "连着5次反面，下一次该出正面了吗？", ACC, shots, REFS,
                   "连着5次反面|下次该【正面】了？",
                   ["“从偶然到必然”对应原书第四章；硬币与折线为模拟示意。",
                    "1913 年蒙特卡洛连开 26 次黑为流传说法，未找到一手出处，片中标“相传”，不给概率。",
                    "Croson & Sundali (2005)：Reno 一家赌场一张轮盘桌 18 小时，139 名玩家 24,131 注；同色连出 1–4 次后押反向 48%，6 次以上 85%。局限：一家赌场一张桌。"],
                   "#赌徒谬误")
