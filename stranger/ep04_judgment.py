"""04 社会审判：为什么不合群，就会被议论？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Icon, Label, Shot, Spark

from . import art as A
from .common import NOVEL, crowd, drop, end_shot, episode, hook, payoff, quote

ACC = "#9A4B5C"
GROUND = A.GROUND_Y
REFS = [NOVEL, "Asch, S. E. (1956). Psychological Monographs.",
        "Bond & Smith (1996). Psychological Bulletin."]


def build():
    shots = [
        hook("不 合群|就 一定 【有问题】？", [
            crowd(330, GROUND, n=5, s=230, spread=420, face_to=480, at=0, enter="none"),
            Fig(860, GROUND, 290, at=0, pose="stand", mood="flat", hair="short", face=-1, enter="none"),
        ], draw=A.ground),
        Shot(2, "团建不去、独自吃饭|这就有问题了？", "灵魂拷问", [
            Card("团建：不去了", 320, 600, 46, at=0, rot=-3, sfx="wood_low"),
            Card("午饭：一个人", 760, 600, 46, at=2, rot=3, sfx="wood_low"),
            Bubble("他是不是有问题？", 540, 880, 46, at=4, sfx="rim"),
        ], text_beat=0, note="开放回路"),
        Shot(4, "你没做错什么|却在群里被“审判”了", "情境演绎", [
            Card("他怎么又不来", 330, 470, 42, at=0, rot=-2, sfx="wood_high"),
            Card("是不是看不起我们", 750, 610, 42, at=2, rot=2, sfx="wood_high"),
            Card("平时也不怎么说话", 330, 750, 42, at=4, rot=-3, sfx="wood_high"),
            Card("怪人吧", 750, 890, 42, at=6, rot=3, sfx="wood_high"),
            Label("你还没开口，已经被定性", 540, 1100, 46, at=10, fill=K.RED, sfx="kick"),
        ], shake=[(10, 8.0)], note="群聊议论逐条弹出"),
        drop("社会审判", "《局外人》第二部", "法庭审的不只是杀人|还有他“不像正常人”", "没哭 抽烟 看喜剧", size=160),
        Shot(4, "检察官：他怀着罪犯的心|埋葬了母亲", "原书 · 第二部", [
            Icon("scale", 540, 450, 150, color=K.INK2, at=0, sfx="wood_low"),
            Card("我控告这个人，|怀着一颗罪犯的心|埋葬了母亲。", 540, 720, 50, at=2, sfx="wood_low"),
            Label("罪名：心“不对”", 540, 1000, 50, at=8, fill=K.RED, sfx="kick"),
            Spark(540, 1000, at=8, colors=[K.RED, K.GOLD]),
        ], flashes=[8], note="检察官原话"),
        Shot(4, "他觉得：大家在讨论我|却好像跟我无关", "原书 · 第二部", [
            Fig(540, GROUND, 270, at=0, pose="sit_sad", mood="flat", hair="short", enter="none"),
            Bubble("他冷血！", 250, 520, 42, at=2, sfx="wood_high"),
            Bubble("他可怜！", 830, 520, 42, at=4, sfx="wood_high"),
            Bubble("他不正常！", 270, 740, 42, at=6, sfx="rim"),
            Label("没人问他自己", 800, 760, 44, at=9, fill=K.RED, sfx="rim"),
        ], draw=A.ground, note="众说纷纭，当事人被排除在外"),
        Shot(4, "心理学家真的测过：|跟着大家答错，有多容易", "研究证据 · Asch", [
            Custom(A.asch, x=540, y=680, at=0, enter="fade", b_hi=4, b_crowd=8),
            Label("明明是 C，大家都说 A", 540, 1150, 46, at=12, fill=K.RED, sfx="kick"),
        ], hits=[(0, "wood_low", 0.7, "线段"), (4, "ding", 0.8, "正确答案 C"), (8, "rim", 0.8, "众人喊 A")],
            research=True, punch=0.02, flashes=[12], note="二次钩子：阿希线段实验"),
        Shot(4, "约75%的人|至少跟着大家错过一次", "研究证据 · Asch", [
            Counter(0, 75, 540, 600, 220, at=0, land=4, suffix="%", sub="的人至少从众一次"),
            Label("阿希 · 1950 年代", 540, 860, 40, at=6, fill=K.DARK, sfx="wood_high"),
            Label("整体约三分之一的回答在从众", 540, 980, 42, at=9, fill=ACC, sfx="ding"),
        ], research=True, note="数字落定"),
        Shot(4, "每个集体都有剧本|不照着演，就被审判", "照见自己", [
            Card("集体剧本|团建要到|午饭要一起|群里要回“收到”", 400, 700, 46, at=0, rot=-2, sfx="wood_low"),
            Icon("check", 700, 590, 80, color=K.GREEN, at=2, sfx="wood_high"),
            Icon("check", 700, 690, 80, color=K.GREEN, at=4, sfx="wood_high"),
            Icon("cross", 700, 790, 80, color=K.RED, at=6, sfx="rim"),
            Label("一项没做到，就被审", 540, 1080, 48, at=10, fill=K.RED, sfx="kick"),
        ], note="集体剧本打勾"),
        quote("剧本", "审判 你 的|不是 对错 是 【剧本】"),
        Shot(4, "常见质疑：他毕竟杀了人|从众也不是铁律", "常见质疑", [
            Card("默尔索确实杀了人", 330, 480, 44, at=0, rot=-3, sfx="wood_low"),
            Label("小说没有替他开脱", 720, 620, 42, at=3, fill=K.RED, sfx="rim"),
            Card("元分析：美国的从众水平|1950 年代以来在下降，|也因文化而异", 540, 870, 40, at=8, rot=2, sfx="wood_low"),
            Label("Bond & Smith 1996", 540, 1100, 38, at=12, fill=K.DARK, sfx="wood_high"),
        ], note="质疑：罪行真实；从众随时代文化变化"),
        payoff("不合群≠有问题|先问剧本合不合理", "先 问|【剧本】 合理 吗", els=[
            Icon("book", 540, 980, 180, color=ACC, at=2, sfx="wood_high")]),
        end_shot(4, REFS, "这周做一件不合群|但不伤人的小事"),
    ]
    return episode(4, "judgment", "社会审判", "为什么不合群，就会被议论？", ACC, shots, REFS,
                   "为什么不合群|就会被【议论】？", [
                       "检察官“我控告这个人怀着一颗罪犯的心埋葬了母亲”、默尔索觉得案件“像是在我之外处理”均出自第二部第四章（意译）。",
                       "Asch（1951/1956）线段判断：约 75% 的参与者至少一次跟随同伴的错误答案；整体约三分之一的关键试次从众。",
                       "质疑：Bond & Smith（1996）元分析 133 项研究，美国的从众水平自 1950 年代以来下降，集体主义文化中更高。小说并未否认默尔索的罪行。",
                       "群聊议论、集体剧本为情境演绎；片尾小练习为生活建议。",
                   ], tags="#从众 #合群")
