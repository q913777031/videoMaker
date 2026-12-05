"""05 此刻：为什么周末躺了两天，还是很累？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Glow, Icon, Label, Shot, Spark

from . import art as A
from .common import NOVEL, drop, end_shot, episode, hook, payoff, quote

ACC = "#2F86A6"
GROUND = A.GROUND_Y
REFS = [NOVEL, "Killingsworth & Gilbert (2010). Science."]


def build():
    shots = [
        hook("躺 了 两天|怎么 还 【更累】 了？", [
            Fig(280, GROUND, 290, at=0, pose="sit_sad", mood="flat", hair="short", enter="none"),
            Custom(A.phone_feed, x=740, y=930, at=2, enter="pop", w=220, h=360, sfx="wood_high"),
        ], draw=A.ground),
        Shot(2, "身体在休息|脑子一刻没停", "灵魂拷问", [
            Icon("cloud", 540, 740, 260, color=K.INK2, at=0, sfx="wood_low"),
            Label("周一的会", 280, 560, 42, at=2, fill=K.DARK, sfx="wood_high"),
            Label("没回的消息", 800, 600, 42, at=4, fill=K.DARK, sfx="wood_high"),
            Label("房贷", 540, 960, 42, at=6, fill=K.RED, sfx="rim"),
        ], text_beat=0, note="开放回路：脑子停不下来"),
        Shot(4, "人躺在沙发上|心却在周一的会上", "情境演绎", [
            Custom(A.bars, x=600, y=560, at=0, enter="none", w=540,
                   items=[("刷手机", 0.8, K.RED, 0), ("想工作", 0.6, K.DARK, 4), ("真在场", 0.1, ACC, 8)]),
            Label("周末两天（示意）", 540, 1040, 40, at=12, fill=K.DARK, sfx="ding"),
        ], hits=[(0, "wood_high", 0.8, "刷手机"), (4, "wood_high", 0.8, "想工作"), (8, "rim", 0.9, "真在场")],
            note="周末时间条（示意）"),
        drop("此刻", "默尔索的感官", "默尔索冷漠吗？|他对此刻，一点都不冷", "海水 阳光 牛奶咖啡"),
        Shot(4, "他爱海水和阳光|身体先于道理活着", "原书 · 第一部", [
            Custom(A.sea, x=540, y=760, at=0, enter="fade", swimmer=True),
            Label("和玛丽游泳", 300, 470, 42, at=4, fill=ACC, sfx="wood_high"),
            Label("太阳晒在背上", 760, 690, 42, at=8, fill=ACC, sfx="wood_high"),
            Label("他说：很舒服", 540, 1110, 46, at=12, fill=K.GOLD, sfx="ding"),
        ], hits=[(0, "wood_low", 0.6, "海浪")], note="海水、阳光、游泳"),
        Shot(4, "他在狱中说：活过一天|就有一辈子的回忆", "原书 · 第二部", [
            Card("只活过一天的人，|也能在监狱里|轻松过上一百年。", 540, 520, 46, at=0, sfx="wood_low"),
            Fig(250, GROUND, 270, at=4, pose="sit", mood="calm", hair="short", sfx="wood_low"),
            Bubble("那天的阳光、海、玛丽……", 620, 860, 38, at=6, think=True, sfx="wood_high"),
            Label("因为他真的“在场”过", 620, 1040, 42, at=11, fill=ACC, sfx="ding"),
        ], draw=A.ground, note="狱中回忆"),
        Shot(4, "科学家真的测过：|我们有多少时间在走神", "研究证据 · 2010", [
            Counter(0, 2250, 540, 540, 170, at=0, land=4, sub="人，手机随机发问"),
            Icon("phone", 330, 900, 170, color=K.INK2, at=6, sfx="wood_high"),
            Bubble("你此刻在想|正在做的事吗？", 720, 880, 40, at=8, sfx="wood_high"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：随机抽样问走神"),
        Shot(4, "近一半时间在走神|而走神时，人更不开心", "研究证据 · 2010", [
            Counter(0, 46.9, 540, 600, 200, at=0, land=4, fmt="{:.1f}", suffix="%", sub="的时间在走神"),
            Label("走神时，人更不开心", 540, 880, 46, at=8, fill=K.RED, sfx="rim"),
            Label("Killingsworth & Gilbert 2010", 540, 1000, 38, at=11, fill=K.DARK, sfx="wood_high"),
        ], research=True, note="数字落定"),
        Shot(4, "累的不是身体|是心一直不在场", "照见自己", [
            Fig(280, GROUND, 280, at=0, pose="sit", mood="flat", hair="short", enter="none"),
            Label("人在，心不在", 280, 600, 42, at=2, fill=K.RED, sfx="rim"),
            Glow(790, 900, 260, at=6, color=K.GOLD, alpha=0.3),
            Fig(790, GROUND, 290, at=6, pose="relax", mood="happy", hair="short", sfx="wood_low"),
            Icon("sun", 930, 470, 130, color=K.GOLD, at=8, sfx="wood_high"),
            Label("人在，心也在", 790, 600, 42, at=10, fill=ACC, sfx="ding"),
        ], draw=A.ground, note="两种周末"),
        quote("在场", "休息 不是 躺着|是 心 【回到】 此刻"),
        Shot(4, "常见质疑：走神不全是坏事|研究也以相关为主", "常见质疑", [
            Card("走神也有用", 330, 480, 44, at=0, rot=-3, sfx="wood_low"),
            Label("做计划、冒灵感都靠它", 660, 640, 40, at=3, fill=ACC, sfx="wood_high"),
            Card("该研究以相关数据为主|（时间先后分析提示|走神在前、不快在后）", 540, 880, 38, at=8, rot=2, sfx="wood_low"),
            Label("不是所有走神都坏", 540, 1100, 42, at=12, fill=K.DARK, sfx="ding"),
        ], note="质疑：走神的益处；相关性"),
        payoff("加缪：幸福就在|对此刻的感受里", "把 心|【带回】 此刻", els=[
            Custom(A.sea, x=540, y=960, at=0, enter="fade", sun=(300, -180))]),
        end_shot(5, REFS, "今晚吃饭时只吃饭|尝出三种味道"),
    ]
    return episode(5, "present", "此刻", "为什么周末躺了两天，还是很累？", ACC, shots, REFS,
                   "为什么周末躺了两天|还是【很累】？", [
                       "默尔索与玛丽在海里游泳、晒太阳（第一部）；狱中他说只活过一天的人也能在监狱里轻松过上一百年，因为回忆足够多（第二部第二章，意译）。",
                       "Killingsworth & Gilbert（2010, Science）：iPhone 应用随机采样 2250 人，46.9% 的样本在走神，走神时更不快乐；时间滞后分析提示走神常在不快之前。",
                       "质疑：走神对计划、创造有益；该研究为相关设计。",
                       "周末时间条为示意，不是数据；片尾小练习为生活建议。",
                   ], tags="#当下 #休息")
