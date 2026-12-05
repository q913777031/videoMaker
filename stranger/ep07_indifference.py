"""07 温柔的冷漠：为什么想通“没人在乎”，反而轻松了？"""

from adler import kit as K
from adler.core import Bubble, Card, Custom, Fig, Glow, Icon, Label, Shot, Spark

from . import art as A
from .common import NOVEL, crowd, drop, end_shot, episode, hook, payoff, quote

ACC = "#4B4F8C"
GROUND = A.GROUND_Y
REFS = [NOVEL, "Gilovich, Medvec & Savitsky (2000). JPSP."]


def build():
    shots = [
        hook("说错 一句话|【复盘】 了 一整晚？", [
            Fig(280, GROUND, 290, at=0, pose="sit_sad", mood="worried", hair="short", enter="none"),
            Icon("clock", 760, 860, 170, color=K.INK2, at=2, sfx="wood_high"),
            Label("凌晨 2:00", 760, 1040, 42, at=4, fill=K.RED, sfx="rim"),
        ], draw=A.ground),
        Shot(2, "以为人人都记得|其实没几个人在意", "灵魂拷问", [
            Icon("eye", 280, 720, 150, color=K.INK2, at=0, sfx="wood_high"),
            Icon("eye", 540, 640, 170, color=K.INK2, at=1, sfx="wood_high"),
            Icon("eye", 800, 720, 150, color=K.INK2, at=2, sfx="wood_high"),
            Label("看到最后，你会松口气", 540, 960, 44, at=4, fill=ACC),
            Spark(540, 960, at=4, sfx="ding"),
        ], text_beat=0, note="开放回路"),
        Shot(4, "汇报时说错一个数|你觉得全场都在看你", "情境演绎", [
            crowd(540, GROUND, n=6, s=200, spread=760, face_to=0, at=0, enter="none"),
            Fig(540, 760, 260, at=0, pose="point", mood="calm", hair="short", enter="none",
                moves=[(4, dict(mood="surprised", dur=0.2)), (8, dict(pose="cover", mood="worried", dur=0.4))]),
            Bubble("数据……说错了", 800, 470, 40, at=4, sfx="rim"),
            Label("完了，大家都看见了", 540, 400, 44, at=8, fill=K.RED, sfx="kick"),
        ], shake=[(8, 8.0)], note="汇报口误"),
        drop("温柔的冷漠", "小说的最后一页", "默尔索在最后一夜|想通了一件事", "星光 夜风 平静", size=140),
        Shot(4, "那一夜，星光、夜风|他第一次心里平静", "原书 · 结尾", [
            Custom(A.stars, x=540, y=760, at=0, enter="fade", w=900, h=640),
            Label("神父走了", 540, 540, 42, at=2, fill=K.DARK, sfx="wood_low"),
            Label("夜晚的气息涌进来", 540, 760, 42, at=6, fill=ACC, sfx="wood_high"),
            Label("他第一次觉得平静", 540, 980, 44, at=10, fill=K.GOLD, color=K.INK, sfx="ding"),
        ], note="最后一夜"),
        Shot(4, "世界不在乎你|也就不会审判你", "原书 · 结尾", [
            Glow(540, 680, 420, at=0, alpha=0.25),
            Card("我第一次|向这个世界温柔的冷漠|敞开了心扉……|我曾经幸福，现在仍然幸福。", 540, 680, 46, at=0, sfx="wood_low"),
            Label("不是绝望，是松绑", 540, 1020, 48, at=8, fill=ACC, sfx="rim"),
            Spark(540, 1020, at=8),
        ], note="原文"),
        Shot(4, "心理学家真的测过：|穿件尴尬T恤进教室", "研究证据 · Gilovich 2000", [
            crowd(540, GROUND, n=6, s=190, spread=780, face_to=0, at=6, sfx="wood_low"),
            Fig(540, 820, 280, at=0, pose="stand", mood="worried", hair="short", enter="none"),
            Card("尴尬头像", 540, 660, 34, at=2, fill=K.GOLD, rot=-4, sfx="wood_high"),
            Label("多少人会注意到？", 540, 410, 44, at=10, fill=K.RED, sfx="rim"),
        ], hits=[(0, "kick", 0.7, "二次钩子")], research=True, punch=0.02, flashes=[0], note="二次钩子：尴尬 T 恤"),
        Shot(4, "你以为一半人会注意|实际大约只有一半的一半", "研究证据 · Gilovich 2000", [
            Custom(A.bars, x=600, y=560, at=0, enter="none", w=520,
                   items=[("以为", 0.5, K.RED, 0), ("实际", 0.25, ACC, 6)]),
            Label("高估了大约一倍", 540, 940, 50, at=10, fill=K.RED, sfx="kick"),
            Label("比例为约数（示意）", 540, 1060, 36, at=12, fill=K.DARK, sfx="wood_high"),
        ], hits=[(0, "wood_high", 0.8, "以为"), (6, "ding", 0.9, "实际")], research=True, note="聚光灯效应"),
        Shot(4, "每个人都站在|自己的聚光灯下", "照见自己", [
            Glow(540, 900, 240, at=0, color=K.GOLD, alpha=0.4),
            Fig(540, GROUND, 280, at=0, pose="stand", mood="worried", hair="short", enter="none",
                moves=[(12, dict(mood="smile", dur=0.4))]),
            Glow(220, 930, 170, at=6, color=K.GOLD, alpha=0.35),
            Fig(220, GROUND, 230, at=6, pose="think", mood="worried", color=K.OTHER, hair="long", sfx="wood_low"),
            Glow(860, 930, 170, at=8, color=K.GOLD, alpha=0.35),
            Fig(860, GROUND, 230, at=8, pose="think", mood="worried", color=K.OTHER2, hair="bun", face=-1, sfx="wood_low"),
            Label("大家都在忙自己的灯", 540, 500, 46, at=12, fill=ACC, sfx="ding"),
        ], draw=A.ground, note="每人一盏聚光灯"),
        quote("松绑", "没人 盯着 你|你 就 【自由】 了"),
        Shot(4, "常见质疑：这不就是冷漠？|不，是不再自我审判", "常见质疑", [
            Card("那不就是|没人爱我？", 330, 500, 44, at=0, rot=-3, sfx="wood_low"),
            Label("冷漠 ≠ 没人爱你", 700, 650, 44, at=3, fill=K.RED, sfx="rim"),
            Card("在乎你的人，在乎的是你|不是你那句口误", 540, 880, 40, at=8, rot=2, sfx="wood_low"),
            Label("也不是叫你什么都不在乎", 540, 1100, 40, at=12, fill=K.DARK, sfx="ding"),
        ], note="质疑：冷漠与关爱"),
        payoff("加缪：接受世界的冷漠|反而感到幸福", "我 曾经 幸福|现在 仍然 【幸福】", els=[
            Custom(A.stars, x=540, y=990, at=0, enter="fade", w=900, h=400, n=28, moon=False)]),
        end_shot(7, REFS, "把今天最尴尬的一件事|写下来，再划掉"),
    ]
    return episode(7, "indifference", "温柔的冷漠", "为什么想通“没人在乎”，反而轻松了？", ACC, shots, REFS,
                   "为什么想通“没人在乎”|反而【轻松】了？", [
                       "小说结尾：神父离开后，默尔索在夜里平静下来，“第一次向这个世界温柔的冷漠敞开了心扉……我觉得我过去幸福，现在仍然幸福”（第二部第五章，意译）。",
                       "Gilovich, Medvec & Savitsky（2000, JPSP）：穿尴尬 T 恤进入房间的学生显著高估了注意到 T 恤的人数。二手资料称预估约一半、实际约四分之一，"
                       "原文精确百分比未能核实，片中标为约数与示意。",
                       "质疑：“世界冷漠”不等于没有人关心你；聚光灯效应说的是高估，不是没人看。",
                       "汇报口误、聚光灯为情境演绎；片尾小练习为生活建议。",
                   ], tags="#聚光灯效应 #焦虑")
