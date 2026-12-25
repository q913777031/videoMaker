"""06 均值回归：为什么夸完就退步，骂完反而进步？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, chip_hits, neon_acc

ACC = neon_acc(6, "#2F8A8A")
REFS = [BOOK, "Kahneman (2011). Thinking, Fast and Slow, ch.17.",
        "Galton (1886). Regression towards mediocrity in hereditary stature."]
MONTHS = [("1月", 78), ("2月", 95), ("3月", 81), ("4月", 58), ("5月", 76)]
RANDOM = [72, 81, 66, 93, 75, 69, 84, 57, 77, 74]


def _x(i, n=5, w=800):
    return 540 - w / 2 + (i + 0.5) * w / n

CHIPS = [(5, 0), (6, 0), (7, 1)]


def build():
    shots = [
        ask("上次 夸了 他|这次 就 【搞砸】？", [
            Fig(540, A.GROUND_Y, 340, at=0, pose="cheer", mood="happy", hair="short",
                moves=[(4, dict(pose="sad", mood="sad", sfx="rim"))]),
            Bubble("干得漂亮！", 800, 700, 44, at=1, sfx="wood_high"),
        ], note="钩子：被夸后掉链子", y=470),
        Shot(4, "夸完就退步|骂完就进步？", "互动小游戏", [
            Custom(A.bars, x=540, y=850, at=0, enter="none", w=800, h=440, vmax=100, fmt="{:.0f}",
                   items=[(m, v, K.INK3 if v not in (95, 58) else (K.GREEN if v == 95 else K.RED), 2 * i)
                          for i, (m, v) in enumerate(MONTHS)]),
            Label("夸！", _x(1), 540, 42, at=3, fill=K.GREEN, sfx="wood_high"),
            Label("骂！", _x(3), 760, 42, at=7, fill=K.RED, sfx="wood_high"),
        ], hits=[(0, "wood_low", 0.6, "1月"), (2, "ding", 0.7, "2月"), (4, "rim", 0.8, "3月"), (6, "rim", 0.8, "4月"),
                 (8, "ding", 0.7, "5月")], punch=0.02, note="同事月度业绩（示意）"),
        Shot(2, "难道骂人|比夸人更管用？", "互动下注", [
            Pops("骂 比 夸 更 【管用】？", 540, 470, 84, at=0, step=1),
            Custom(A.bet, x=540, y=950, at=0, enter="none", zones=["骂|更管用", "只是|运气"], b0=2, chips=CHIPS,
                   sign_text="看到最后开奖"),
        ], text_beat=0, hits=[(0, "tom", 0.8, "开盘")] + chip_hits(CHIPS), punch=0.025, note="下注：骂更管用还是运气"),
        drop("均值回归", "Regression to the Mean", "特别好或特别差之后|下一次往中间靠", "实力 运气 平均", size=190),
        Shot(4, "成绩=实力+运气|运气不会一直站你这边", "机制示意", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=880, h=440, vmax=100, fmt="{:.0f}", ref=75, bw=56, vsize=34, lsize=28,
                   items=[(str(i + 1), v, K.GREEN if v == 93 else (K.RED if v == 57 else K.INK3), i * 0.6)
                          for i, v in enumerate(RANDOM)]),
            Label("运气好", 540 - 440 + 3.5 * 88, 500, 40, at=8, fill=K.GREEN, sfx="wood_high"),
            Label("运气差", 540 - 440 + 7.5 * 88, 1150, 40, at=10, fill=K.RED, sfx="wood_high"),
            Label("虚线 = 平均水平", 800, 470, 36, at=0, fill=K.INK2),
        ], hits=[(0, "wood_low", 0.6, "柱")], note="10 次成绩围绕平均波动（示意）"),
        quote("不是 夸 坏了|是 运气 【回来了】"),
        Shot(4, "卡尼曼听飞行教官说：|夸了会退步，骂了会进步", "研究证据 · 卡尼曼回忆", [
            Fig(300, A.GROUND_Y, 320, at=0, pose="point", mood="angry", hair="short", color="#6C7A55", sfx="wood_low"),
            Bubble("夸了就退步！", 560, 640, 44, at=2, sfx="wood_high"),
            Card("以色列空军", 800, 900, 46, at=6, rot=3, fill=ACC, color=K.PAPER, sfx="wood_low"),
        ], draw=A.ground, research=True, punch=0.02, flashes=[2], note="二次钩子：Kahneman 自传与《思考，快与慢》第 17 章"),
        Shot(4, "他让学员背身投硬币|最准的人，第二次多半变差", "研究证据 · 卡尼曼回忆", [
            Icon("target", 540, 640, 260, color=K.RED, at=0, sfx="wood_low"),
            Label("第一次：最准", 330, 960, 44, at=4, fill=K.GREEN, sfx="ding"),
            Label("第二次：变差", 750, 960, 44, at=8, fill=K.RED, sfx="rim"),
        ], research=True, note="课堂演示，属轶事而非对照研究"),
        Shot(4, "高尔顿量了928个孩子：|父母越高，孩子越往平均靠", "研究证据 · Galton 1886", [
            Counter(0, 928, 540, 560, 200, at=0, land=4, sub="名成年子女（205 对父母）"),
            Fig(380, A.GROUND_Y, 330, at=6, pose="stand", hair="short", color=K.OTHER2, sfx="wood_low"),
            Fig(620, A.GROUND_Y, 280, at=8, pose="wave", hair="short", mood="smile", sfx="wood_high"),
            Label("偏离只剩约 2/3", 820, 900, 40, at=10, fill=ACC, sfx="ding"),
        ], draw=A.ground, research=True, note="子女偏离均值约为父母的 2/3"),
        slam("回归", "别 把 运气|当成 【因果】", "极端之后|本来就会回到平均", size=220),
        Shot(4, "常见质疑：那夸奖就没用？|要和不夸的人比才知道", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Label("夸的一组", 330, 720, 46, at=2, fill=K.GREEN, sfx="wood_high"),
            Label("不夸的一组", 750, 720, 46, at=4, fill=K.INK3, sfx="wood_high"),
            Label("都会回归，比差值", 540, 960, 46, at=8, fill=ACC, sfx="ding"),
        ], note="边界：回归不代表夸奖无效，要靠对照比较"),
        tip("评价一个人|看多次的平均", "看 平均|别看 【一次】", 130),
        end_shot(REFS, "07 马尔可夫链：输入法怎么猜到你下一个词？"),
    ]
    return episode(6, "regress", "均值回归", "为什么夸完就退步，骂完反而进步？", ACC, shots, REFS,
                   "夸完就退步|骂完就【进步】？",
                   ["对应原书“预测未来”相关章节；月度业绩、10 次成绩为示意。",
                    "Kahneman 飞行教官故事见其 2002 年诺奖自传与《思考，快与慢》第 17 章，属轶事。",
                    "Galton (1886)：205 对父母、928 名成年子女，子女偏离均值约为父母的 2/3。"],
                   "#职场")
