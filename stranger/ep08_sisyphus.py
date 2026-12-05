"""08 西西弗：为什么推不完的石头，也能推得快乐？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Icon, Label, Shot, Spark

from . import art as A
from .common import MYTH, drop, end_shot, episode, hook, payoff, quote

ACC = "#7A8B3A"
GROUND = A.GROUND_Y
REFS = [MYTH, "Ariely, Kamenica & Prelec (2008). JEBO."]


def build():
    shots = [
        hook("推 不完 的 石头|也 能 【快乐】？", [
            Custom(A.inbox, x=540, y=950, at=0, enter="none", n=99, b0=0, b1=6, b_clear=99),
        ]),
        Shot(2, "收件箱清零又满|像推不完的石头", "灵魂拷问", [
            Custom(A.inbox, x=540, y=740, at=0, enter="none", n=99, b0=-8, b1=-7, b_clear=2),
            Label("又满了", 820, 560, 44, at=6, fill=K.RED),
        ], hits=[(2, "ding", 0.9, "清零"), (6, "rim", 0.9, "又满")], text_beat=0, note="开放回路"),
        Shot(4, "诸神罚他推石上山|到顶就滚下，永远重来", "原书 · 《西西弗神话》", [
            Custom(A.sisyphus, x=540, y=860, at=0, enter="fade", mood="worried"),
            Label("诸神的惩罚", 280, 480, 42, at=2, fill=K.DARK, sfx="wood_low"),
            Label("推到山顶，石头滚落", 700, 540, 42, at=6, fill=K.DARK, sfx="rim"),
            Label("永远重来", 540, 1180, 48, at=10, fill=K.RED, sfx="kick"),
        ], shake=[(10, 8.0)], note="神话"),
        drop("西西弗", "Sisyphe · 《西西弗神话》", "加缪说：西西弗|是荒诞的英雄", "清醒 不逃 继续推"),
        Shot(4, "加缪最在意的|是他走下山的那段路", "原书 · 《西西弗神话》", [
            Label("下山的这一段", 540, 470, 44, at=0, fill=ACC, sfx="wood_low"),
            Fig(860, GROUND, 290, at=0, pose="stand", mood="calm", hair="short", face=-1, enter="fade",
                moves=[(2, dict(x=260, dur=5.0))]),
            Bubble("我知道这一切", 620, 760, 42, at=8, think=True, sfx="wood_high"),
            Label("这一刻，他比石头更强", 540, 1190, 44, at=12, fill=K.GOLD, color=K.INK, sfx="ding"),
        ], draw=A.ground, hits=[(2, "tom", 0.6, "下山")], note="下山时的清醒"),
        Shot(4, "攀登本身|就足以充实一颗心", "原书 · 《西西弗神话》", [
            Card("登上顶峰的斗争本身，|足以充实一颗人心。", 540, 620, 50, at=0, sfx="wood_low"),
            Label("意义不在山顶", 540, 880, 44, at=6, fill=K.DARK, sfx="rim"),
            Label("在推的每一步", 540, 1000, 48, at=9, fill=ACC, sfx="ding"),
            Spark(540, 1000, at=9),
        ], note="原文"),
        Shot(4, "经济学家真的做过：|拼好就被当面拆掉", "研究证据 · Ariely 2008", [
            Counter(0, 40, 540, 520, 200, at=0, land=4, sub="名学生拼乐高机器人"),
            Icon("puzzle", 540, 880, 200, color=ACC, at=6, sfx="wood_high"),
            Label("每多拼一个，钱更少", 540, 1100, 44, at=10, fill=K.RED, sfx="rim"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：乐高实验"),
        Shot(4, "拼好留着：平均10.6个|当面拆掉：只有7.2个", "研究证据 · Ariely 2008", [
            Custom(A.lego, x=540, y=700, at=0, enter="fade", keep=list(range(11)), broke=[2, 6, 10]),
            Label("平均 10.6 个", 310, 1060, 42, at=12, fill=K.GREEN, sfx="ding"),
            Label("平均 7.2 个", 770, 1060, 42, at=13, fill=K.RED, sfx="rim"),
        ], hits=[(2, "shaker", 0.7, "拆掉"), (6, "shaker", 0.7, "拆掉"), (10, "shaker", 0.7, "拆掉")],
            research=True, note="左边堆起来，右边被拆"),
        Shot(4, "推得动的秘诀|是让自己看见“堆起来”", "照见自己", [
            Card("周报", 270, 480, 46, at=0, rot=-3, sfx="wood_high"),
            Card("回不完的消息", 780, 560, 46, at=2, rot=3, sfx="wood_high"),
            Card("带不完的娃", 300, 700, 46, at=4, rot=-2, sfx="wood_high"),
            Card("还不完的房贷", 780, 820, 46, at=6, rot=2, sfx="wood_high"),
            Label("看见“堆起来”，人才推得动", 540, 1060, 46, at=10, fill=ACC, sfx="kick"),
        ], note="各自的石头"),
        quote("幸福", "要 想象|西西弗 是 【幸福】 的"),
        Shot(4, "常见质疑：这是劝人忍？|实验样本也偏小", "常见质疑", [
            Card("这是叫人|忍受压榨？", 330, 500, 44, at=0, rot=-3, sfx="wood_low"),
            Label("不，荒诞也包括反抗", 700, 650, 42, at=3, fill=K.RED, sfx="rim"),
            Card("乐高实验只有 40 人|结论需要更多验证", 540, 880, 40, at=8, rot=2, sfx="wood_low"),
            Label("小样本 · 谨慎看待", 540, 1080, 40, at=12, fill=K.DARK, sfx="wood_high"),
        ], note="质疑：不是劝忍；小样本"),
        payoff("系列的答案：|麻木之后，清醒地活", "清醒 地|【推】 下去", els=[
            Custom(A.sisyphus, x=540, y=1000, at=0, enter="fade")]),
        end_shot(8, REFS, "下班前看一眼|今天推上去的那一小段"),
    ]
    return episode(8, "sisyphus", "西西弗", "为什么推不完的石头，也能推得快乐？", ACC, shots, REFS,
                   "推不完的石头|也能推得【快乐】？", [
                       "《西西弗神话》末章：诸神罚西西弗不断把巨石推上山顶，石头又滚落；加缪关注他下山的时刻，“他比他的石头更强”；"
                       "“登上顶峰的斗争本身足以充实一颗人心。应当想象西西弗是幸福的。”（意译）",
                       "Ariely, Kamenica & Prelec（2008, JEBO）：40 名学生（每组 20 人）按递减工资拼 Bionicle 乐高；拼好后留在桌上的组平均拼 10.6 个，"
                       "当面被拆掉重拼的“西西弗”组平均 7.2 个。",
                       "质疑：样本小；加缪的“幸福”不是劝人忍受不合理处境（见第 06 讲“反抗”）。",
                       "收件箱、各自的石头为情境演绎；片尾小练习为生活建议。",
                   ], tags="#西西弗 #工作意义")
