"""02 荒诞：为什么一闲下来，就心慌想刷手机？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Glow, Icon, Label, Shot, Spark

from . import art as A
from .common import MYTH, drop, end_shot, episode, hook, payoff, quote

ACC = "#5B6FA8"
GROUND = A.GROUND_Y
REFS = [MYTH, "Wilson et al. (2014). Just think. Science.",
        "Fox et al. (2014). Frontiers in Psychology."]

STAGE = ["起床", "地铁", "工位", "睡觉"]


def build():
    shots = [
        hook("一 闲 下来|就 心慌 想 【刷手机】？", [
            Fig(280, GROUND, 290, at=0, pose="sit", mood="worried", hair="short", enter="none"),
            Custom(A.phone_feed, x=740, y=930, at=2, enter="pop", w=220, h=360, sfx="wood_high"),
        ], draw=A.ground),
        Shot(2, "不是你没自制力|是怕听见一个问题", "灵魂拷问", [
            Glow(540, 760, 340, at=0),
            Icon("question", 540, 760, 260, color=ACC, at=0, sfx="wood_low"),
            Label("看到最后，你会听见它", 540, 1000, 44, at=4, fill=K.DARK),
            Spark(540, 760, at=4, sfx="ding"),
        ], text_beat=0, note="开放回路：那个问题"),
        Shot(4, "周日下午突然没事干|念头一冒，赶紧拿手机", "情境演绎", [
            Fig(300, GROUND, 300, at=0, pose="relax", mood="calm", hair="short", enter="none",
                moves=[(6, dict(pose="think", mood="worried", dur=0.5)), (12, dict(pose="sit", mood="flat", dur=0.4))]),
            Icon("clock", 780, 480, 150, color=K.INK2, at=0, sfx="wood_low"),
            Label("无事可做", 780, 640, 44, at=2, fill=K.DARK, sfx="wood_high"),
            Bubble("我到底|在忙什么？", 560, 700, 44, at=6, think=True, sfx="wood_high"),
            Icon("phone", 760, 930, 160, color=K.INK2, at=10, sfx="rim"),
            Label("先刷会儿", 760, 1100, 46, at=12, fill=K.RED, sfx="kick"),
        ], draw=A.ground, shake=[(12, 8.0)], note="念头冒出，立刻拿起手机"),
        drop("荒诞", "L'Absurde · 《西西弗神话》", "加缪把这个瞬间|叫作“荒诞”", "想要意义 世界沉默 撞上了"),
        Shot(4, "荒诞不在人，也不在世界|在两者撞上的那一刻", "原书 · 大意", [
            Card("人：|我想知道为什么", 300, 640, 46, at=4, enter="slide_l", dur=0.5, sfx="kick"),
            Card("世界：|……（沉默）", 780, 640, 46, at=4, enter="slide_r", dur=0.5, fill="#E3E6EE"),
            Spark(540, 640, at=4, colors=[K.RED, K.GOLD]),
            Label("荒诞 = 人的追问 × 世界的沉默", 540, 900, 44, at=8, fill=ACC, sfx="ding"),
            Label("不是你坏了，是你醒了", 540, 1060, 46, at=12, fill=K.RED, sfx="rim"),
        ], flashes=[4], shake=[(4, 10.0)], note="两张卡相撞：追问 × 沉默"),
        Shot(4, "加缪：日常的布景|有时会突然塌掉", "原书 · 《西西弗神话》", [
            *[Card(w, 210 + i * 220, 620, 50, at=i, rot=(-3 if i % 2 else 3), alpha=1.0, sfx="wood_high",
                   moves=[(8, dict(y=1180, rot=(40 if i % 2 else -40), alpha=0.0, dur=0.6, ease="in"))])
              for i, w in enumerate(STAGE)],
            Icon("question", 540, 760, 220, color=K.RED, at=10, sfx="kick"),
            Icon("phone", 840, 980, 130, color=K.INK2, at=12, sfx="rim"),
            Label("赶紧补上", 840, 1120, 40, at=12, fill=K.DARK),
        ], hits=[(8, "tom", 0.8, "布景塌下")], flashes=[10], note="日常布景塌下，问号露出，手机赶来补位"),
        Shot(4, "科学家真的测过：|独处15分钟，宁可电自己", "研究证据 · Wilson 2014", [
            Counter(0, 15, 540, 520, 200, at=0, land=4, sub="分钟，独自坐着只想事"),
            Fig(300, GROUND, 290, at=6, pose="sit", mood="worried", hair="short", sfx="wood_low"),
            Custom(A.button, x=720, y=960, at=8, enter="pop", presses=[10, 12, 14], label=False),
        ], hits=[(10, "rim", 0.8, "按下"), (12, "rim", 0.8, "按下"), (14, "rim", 0.9, "按下")], draw=A.ground,
            research=True, punch=0.02, flashes=[4], note="二次钩子：独坐 15 分钟，可以按键电自己"),
        Shot(4, "宁可按电击也不想独处：|男性67%，女性25%", "研究证据 · Wilson 2014", [
            Counter(0, 67, 310, 640, 170, at=0, land=4, suffix="%", sub="男性（12/18）"),
            Counter(0, 25, 770, 640, 170, at=4, land=8, suffix="%", sub="女性（6/24）", color=ACC),
            Label("都至少电了自己一次", 540, 960, 46, at=11, fill=K.RED, sfx="kick"),
        ], research=True, note="数字落定"),
        Shot(4, "短视频、群消息、加班|都在帮我们躲开那个问题", "照见自己", [
            Custom(A.phone_feed, x=540, y=760, at=0, enter="pop", w=260, h=460, hot=10),
            Label("短视频", 230, 520, 42, at=2, fill=K.DARK, sfx="wood_high"),
            Label("群消息", 850, 600, 42, at=4, fill=K.DARK, sfx="wood_high"),
            Label("加班", 230, 900, 42, at=6, fill=K.DARK, sfx="wood_high"),
            Label("购物车", 850, 980, 42, at=8, fill=K.DARK, sfx="wood_high"),
            Label("都是在躲那个“为什么”", 540, 1150, 46, at=12, fill=K.RED, sfx="kick"),
        ], hits=[(0, "wood_low", 0.7, "手机")], note="各种填充物围着手机"),
        quote("空", "不是 你 闲不住|是 不敢 面对 【空】"),
        Shot(4, "常见质疑：这个实验|可能被过度解读了", "常见质疑", [
            Card("同一批数据：|57% 一次都没电", 330, 500, 44, at=0, rot=-3, sfx="wood_low"),
            Label("电一下，也许只是好奇", 640, 700, 42, at=4, fill=ACC, sfx="wood_high"),
            Card("15 分钟里，大部分时间|人们还是在想事", 540, 900, 42, at=8, rot=2, sfx="wood_low"),
            Label("Fox 等 2014 的商榷", 540, 1110, 38, at=11, fill=K.DARK, sfx="ding"),
        ], note="质疑：解读之争"),
        payoff("加缪：荒诞是起点|不是终点", "看见 空|才算 【醒来】", els=[
            Icon("sun", 540, 980, 200, color=K.GOLD, at=2, sfx="wood_high")]),
        end_shot(2, REFS, "睡前留 10 分钟|不看手机，只是坐着"),
    ]
    return episode(2, "absurd", "荒诞", "为什么一闲下来，就心慌想刷手机？", ACC, shots, REFS,
                   "为什么一闲下来|就心慌想【刷手机】？", [
                       "“荒诞产生于人类的呼唤与世界无理的沉默之间的对峙”、“有时布景会崩塌”、“厌倦……同时开启了意识的运动”出自《西西弗神话》（1942）“荒诞的推理”部分；片中为意译。",
                       "Wilson 等（2014, Science）研究 10：独处思考 15 分钟期间可按键自我电击；在事先表示愿意付钱避免电击的参与者中，"
                       "67% 的男性（12/18）与 25% 的女性（6/24）至少电了自己一次。",
                       "质疑：Fox 等（2014, Frontiers in Psychology）指出该研究中 57% 的参与者从未电击、仅 17% 超过两次，认为“思考令人厌恶”的结论被过度解读。",
                       "周日下午、手机信息流为情境演绎；片尾小练习为生活建议。",
                   ], tags="#荒诞 #独处")
