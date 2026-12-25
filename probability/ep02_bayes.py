"""02 贝叶斯：体检查出阳性，真得病的概率有多大？"""

from adler import kit as K
from adler.core import Bubble, Card, Counter, Custom, Fig, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, neon_acc

ACC = neon_acc(2, "#C0504D")
REFS = [BOOK, "Gigerenzer et al. (2007). Helping doctors and patients make sense of health statistics. PSPI."]
OPTS = ["90%", "50%", "10%"]


def build():
    shots = [
        ask("体检 结果|【阳性】！", [
            Custom(A.report, x=540, y=900, at=0, enter="pop", stamp=4),
        ], hits=[(4, "rim", 1.0, "阳性印章")], note="钩子：体检报告盖上阳性"),
        Shot(4, "这种检查九成能查出病|真得病的概率多大？", "互动小游戏", [
            Custom(A.countdown, x=540, y=470, at=0, enter="none"),
            Custom(A.options, x=540, y=880, at=0, enter="none", items=OPTS, b0=1, right=2),
            Pops("你 选 【哪个】？", 540, 1170, 70, at=8, step=1),
        ], hits=[(0, "wood_high", 0.9, "3"), (2, "wood_high", 0.9, "2"), (4, "rim", 1.0, "1"), (6, "kick", 0.9, "时间到")],
            flashes=[6], shake=[(6, 12.0)], punch=0.025, note="倒计时三选一"),
        Shot(2, "看到最后|你会算出这个数", "互动小游戏", [
            Custom(A.options, x=540, y=880, at=0, enter="none", items=OPTS, b0=-20, right=2, pick=1),
            Pops("答案 只有 约 【10%】", 540, 520, 80, at=2, step=1),
        ], text_beat=0, hits=[(1, "ding", 0.9, "揭晓")], note="揭晓：约 1/10"),
        drop("贝叶斯", "Bayes' Rule", "新证据要和|原来的【基础比例】一起看", "先验 证据 更新", size=200),
        Shot(4, "1000人里10人有病|其中9人查出阳性", "机制示意", [
            Custom(A.dots, x=540, y=760, at=0, enter="none", n=1000, cols=40, r=8, gap=20, shape="dot",
                   groups=[(2, 0, 10, K.RED)], box=[(6, 0, 9, "阳性 9 人")]),
            Label("990 人没病", 540, 1150, 44, at=10, fill=K.INK2, sfx="wood_high"),
        ], hits=[(0, "wood_low", 0.6, "千人点阵"), (2, "rim", 0.9, "10 人患病"), (6, "ding", 0.8, "9 人阳性")],
            note="自然频数：1000 人中 10 人患病，9 人阳性"),
        Shot(4, "没病的990人里|约89人被误报阳性", "机制示意", [
            Custom(A.dots, x=540, y=700, at=0, enter="none", n=1000, cols=40, r=8, gap=20,
                   groups=[(-9, 0, 10, K.RED), (2, 10, 89, K.GOLD)], b0=-9),
            Pops("9 ÷ (9+89) ≈ 【9%】", 540, 1080, 80, at=8, step=1),
        ], hits=[(2, "rim", 0.9, "89 人误报")], punch=0.02, flashes=[11], note="98 个阳性里只有 9 个真病"),
        Shot(4, "科学家真的考过医生：|160位妇科医生做这道题", "研究证据 · Gigerenzer 2007", [
            Counter(0, 160, 540, 540, 200, at=0, land=4, sub="位妇科医生"),
            Fig(300, A.GROUND_Y, 300, at=6, pose="think", mood="worried", hair="short", color="#E9E4DA", sfx="wood_low"),
            Bubble("应该是90%吧…", 520, 800, 42, at=8, think=True, sfx="wood_high"),
            Custom(A.report, x=820, y=960, at=10, enter="pop", scale=0.55, stamp=-9, sfx="wood_low"),
        ], draw=A.ground, research=True, punch=0.02, flashes=[4], note="二次钩子：医生也被考倒"),
        Shot(4, "只有21%答对|比四选一瞎猜还低", "研究证据 · Gigerenzer 2007", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=600, h=420, vmax=100, ref=25, ref_label="瞎猜 25%",
                   items=[("医生答对", 21, K.RED, 4)]),
            Pops("多数 人 答 【90%】 或 81%", 540, 470, 62, at=8, step=1),
        ], hits=[(4, "rim", 1.0, "21%")], research=True, note="培训前 21% 答对"),
        Shot(4, "换成“1000人里几个”|87%的人就答对了", "研究证据 · Gigerenzer 2007", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=760, h=420, vmax=100,
                   items=[("换算前", 21, K.RED, 0), ("换算后", 87, K.GREEN, 4)]),
            Spark(730, 520, at=4, sfx="clap"),
        ], hits=[(4, "ding", 0.9, "87%")], research=True, note="自然频数培训后 87% 答对（同一批人前后对比）"),
        slam("基础比例", "先问 【本来】 有 多少", "判断之前|先看基础比例", size=170),
        Shot(4, "常见质疑：我有症状呢？|那基础比例就不是1%了", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Label("有症状、家族史", 330, 700, 44, at=2, fill=ACC, sfx="wood_high"),
            Label("先验更高", 760, 700, 44, at=4, fill=K.RED, sfx="rim"),
            Label("阳性要复查，别不当回事", 540, 960, 44, at=8, fill=K.GREEN, sfx="ding"),
        ], note="边界：先验随人群变化；阳性要复查"),
        tip("一个阳性|先问一千人里几个", "一千人 里|【几个】？", 130),
        end_shot(REFS, "03 相对风险：新闻说风险翻倍，该慌吗？"),
    ]
    return episode(2, "bayes", "贝叶斯", "体检查出阳性，真得病的概率有多大？", ACC, shots, REFS,
                   "查出阳性|真【得病】了吗？",
                   ["“信念更新”对应原书第二章；体检报告与点阵为示意。",
                    "Gigerenzer 等 (2007, PSPI)：160 名妇科医生，患病率 1%、敏感度 90%、假阳性率 9%；培训前 21% 答对，自然频数培训后 87%（同一批人前后对比）。",
                    "1000 人中 10 人患病、9 人阳性；990 人中约 89 人假阳性；9/98≈9%。"],
                   "#贝叶斯")
