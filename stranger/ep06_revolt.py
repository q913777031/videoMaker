"""06 反抗：为什么看透了工作，还要好好干？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Icon, Label, Shot, Spark
from scarcity import art as SA

from . import art as A
from .common import MYTH, drop, end_shot, episode, hook, payoff, quote

ACC = "#C0612B"
GROUND = A.GROUND_Y
REFS = [MYTH, "Camus, A. (1951). L'Homme révolté（《反抗者》）.",
        "Wrzesniewski et al. (1997). Jobs, careers, and callings."]


def build():
    shots = [
        hook("看透 了 工作|还要 【好好干】 吗？", [
            Custom(SA.laptop, x=660, y=930, at=0, enter="fade", w=420, h=270, p0=0.9, p1=1.0, b0=0, b1=6,
                   title="方案_v9.pptx"),
            Fig(250, GROUND, 290, at=0, pose="sit", mood="worried", hair="short", enter="none"),
        ], draw=A.ground),
        Shot(2, "方案可能没人看|那做好它图什么？", "灵魂拷问", [
            Card("方案_v9", 540, 680, 60, at=0, sfx="wood_low"),
            Label("项目被砍", 780, 560, 42, at=2, fill=K.RED, sfx="rim"),
            Icon("question", 540, 930, 160, color=ACC, at=4, sfx="ding"),
            Spark(540, 930, at=4),
        ], text_beat=0, note="开放回路"),
        Shot(4, "看透之后，人通常两条路|摆烂，或者骗自己", "情境演绎", [
            Card("A. 摆烂：反正没意义", 540, 480, 46, at=0, rot=-2, sfx="wood_low"),
            Card("B. 骗自己：以后会好的", 540, 680, 46, at=4, rot=2, sfx="wood_low"),
            Card("C. ？？？", 540, 880, 50, at=8, rot=-1, sfx="rim"),
            Label("加缪选了第三条", 540, 1080, 48, at=12, fill=ACC, sfx="kick"),
        ], shake=[(12, 8.0)], note="三条路"),
        drop("反抗", "La Révolte · 《西西弗神话》", "加缪的第三条路：|清醒地继续，就是反抗", "不逃避 不骗自己 继续干"),
        Shot(4, "荒诞的三个结论：|反抗、自由、激情", "原书 · 《西西弗神话》", [
            Card("反抗：不接受，也不逃走", 540, 480, 44, at=0, rot=-2, sfx="wood_low"),
            Card("自由：不再被“以后”绑住", 540, 680, 44, at=4, rot=2, sfx="wood_low"),
            Card("激情：把眼前过足", 540, 880, 44, at=8, rot=-2, sfx="wood_low"),
            Label("—— 《西西弗神话》", 700, 1060, 38, at=12, fill=K.DARK, sfx="ding"),
        ], note="三个结论"),
        Shot(4, "临刑前，神父劝他信上帝|他拒绝了", "原书 · 结尾", [
            Fig(250, GROUND, 290, at=0, pose="give", mood="calm", color=K.OTHER2, hair="cap", enter="none"),
            Fig(820, GROUND, 290, at=0, pose="stand", mood="flat", hair="short", face=-1, enter="none",
                moves=[(6, dict(pose="fist", mood="angry", dur=0.3)), (12, dict(pose="stand", mood="calm", dur=0.6))]),
            Bubble("你要相信上帝", 300, 640, 42, at=2, sfx="wood_high"),
            Bubble("剩下的时间|我不想浪费", 790, 640, 42, at=6, sfx="kick"),
            Label("然后，他平静下来", 540, 820, 42, at=12, fill=ACC, sfx="ding"),
        ], draw=A.ground, shake=[(6, 10.0)], note="神父与默尔索"),
        Shot(4, "心理学家真的问过：|同一份工作，意义能差多少", "研究证据 · 1997", [
            Counter(0, 24, 540, 520, 200, at=0, land=4, sub="名同一岗位的行政助理"),
            Fig(270, GROUND, 250, at=6, pose="stand", mood="calm", color=K.OTHER, hair="long", sfx="wood_low"),
            Fig(540, GROUND, 250, at=8, pose="stand", mood="calm", color=K.OTHER2, hair="bun", sfx="wood_low"),
            Fig(810, GROUND, 250, at=10, pose="stand", mood="calm", color=K.OTHER3, hair="short", sfx="wood_low"),
        ], draw=A.ground, research=True, punch=0.02, flashes=[4], note="二次钩子：同岗位三个人"),
        Shot(4, "看作差事、职业、使命的|大致各占三分之一", "研究证据 · 1997", [
            Custom(A.bars, x=620, y=520, at=0, enter="none", w=440,
                   items=[("差事", 1 / 3, K.INK2, 0), ("职业", 1 / 3, K.GOLD, 4), ("使命", 1 / 3, ACC, 8)]),
            Label("同样的活，三种活法", 540, 1040, 46, at=12, fill=K.RED, sfx="kick"),
        ], hits=[(0, "wood_high", 0.8, "差事"), (4, "wood_high", 0.8, "职业"), (8, "ding", 0.9, "使命")],
            research=True, note="三种取向各约三分之一"),
        Shot(4, "交差是给老板的|做好，是给自己的", "照见自己", [
            Card("老板的标准：|能交差就行", 320, 520, 44, at=0, rot=-3, sfx="wood_low"),
            Card("我的标准：|这页图表要清楚", 760, 740, 44, at=4, rot=3, sfx="wood_high"),
            Icon("check", 760, 950, 130, color=K.GREEN, at=8, sfx="ding"),
            Label("这一部分，只属于你", 540, 1130, 46, at=12, fill=ACC, sfx="kick"),
        ], note="两种标准"),
        quote("反抗", "我 反抗|故 【我们】 存在"),
        Shot(4, "常见质疑：这是自我PUA？|反抗也包括说“不”", "常见质疑", [
            Card("这不就是|自己给自己画饼？", 330, 490, 44, at=0, rot=-3, sfx="wood_low"),
            Label("反抗 ≠ 无条件卖命", 700, 650, 42, at=3, fill=K.RED, sfx="rim"),
            Card("研究也提醒：使命感|可能被用来|让人付出更多、拿得更少", 540, 880, 38, at=8, rot=2, sfx="wood_low"),
            Label("动物园饲养员研究 · 2009", 540, 1110, 38, at=12, fill=K.DARK, sfx="wood_high"),
        ], note="质疑：使命感的双刃剑"),
        payoff("加缪：正是反抗|给了生命价值", "不 逃 不 骗|【清醒】 地 干", els=[
            Fig(540, GROUND, 260, at=2, pose="fist", mood="happy", hair="short", sfx="wood_high")]),
        end_shot(6, REFS, "给手上一件小事|定一个只属于你的标准"),
    ]
    return episode(6, "revolt", "反抗", "为什么看透了工作，还要好好干？", ACC, shots, REFS,
                   "为什么看透了工作|还要【好好干】？", [
                       "《西西弗神话》从荒诞推出三个结论：反抗、自由、激情；“这种反抗赋予生命以价值”（意译）。加缪在书中拒绝“逃避”与“希望的跳跃”两种回应，片中以“摆烂 / 骗自己”通俗化。",
                       "“我反抗，故我们存在”出自《反抗者》（1951）。临刑前神父来访，默尔索拒绝谈上帝、不愿浪费剩下的时间，随后归于平静（第二部第五章，意译）。",
                       "Wrzesniewski 等（1997, JRP）：196 名员工能清楚区分把工作看作差事、职业或使命；其中 24 名同岗位行政助理三种取向分布大致均匀。",
                       "质疑：Bunderson & Thompson（2009, ASQ）动物园饲养员研究指出使命感是双刃剑，可能促使人牺牲薪酬与时间。",
                       "三条路、两种标准为情境演绎；片尾小练习为生活建议。",
                   ], tags="#反抗 #工作意义")
