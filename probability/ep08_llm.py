"""08 大语言模型：AI 为什么会一本正经地胡说八道？"""

from adler import kit as K
from adler.core import Card, Counter, Custom, Icon, Label, Pops, Shot, Spark, end_shot

from . import art as A
from .common import BOOK, ask, drop, episode, quote, slam, tip, chip_hits, neon_acc

ACC = neon_acc(8, "#5B5FC7")
REFS = [BOOK, "Shannon (1951). Prediction and entropy of printed English. BSTJ.",
        "Kalai, Nachum, Vempala & Zhang (2025). Why language models hallucinate. arXiv."]

CHIPS = [(2, 0), (3, 0), (4, 1)]


def build():
    shots = [
        ask("AI 一本正经|【胡说八道】？", [
            Custom(A.phone_screen, x=540, y=980, at=0, enter="pop", title="AI 助手", h=600,
                   lines=[(1, "王教授的生日是哪天？", False), (3, "是 3 月 7 日。", True), (5, "（再问一次）是 9 月 15 日。", True)]),
        ], hits=[(3, "wood_high", 0.7, "回答"), (5, "rim", 0.9, "又一个答案")], note="钩子：同一问题两个笃定答案（示意）"),
        Shot(4, "大模型每一步|都在猜下一个词", "互动小游戏", [
            Custom(A.chain, x=540, y=540, at=0, enter="none", words=[(0, "今天")],
                   cands=[(2, "天气", 0.38), (3, "下班", 0.22), (4, "我", 0.15)], cy=200),
            Label("挑一个，接着猜", 540, 1180, 48, at=10, fill=ACC, sfx="ding"),
        ], hits=[(0, "wood_low", 0.7, "今天"), (2, "wood_high", 0.7, "候选"), (3, "wood_high", 0.7, "候选"),
                 (4, "wood_high", 0.7, "候选")], punch=0.02, note="候选词概率（示意）"),
        Shot(2, "它不是在查资料|是在接龙", "互动下注", [
            Custom(A.bet, x=540, y=950, at=0, enter="none", zones=["它在|查资料", "它在|猜"], b0=0, chips=CHIPS,
                   right=1, pick=5),
            Pops("它 在 【猜】", 540, 470, 110, at=5, step=1),
        ], text_beat=0, hits=chip_hits(CHIPS) + [(5, "ding", 0.9, "开奖")], punch=0.025, note="下注后当场开奖：它在猜"),
        drop("猜下一个词", "Next-token Prediction", "大模型的本事|就是猜下一个词", "概率 接龙 采样", size=150),
        Shot(4, "生日这种冷门事实|每个答案概率都很低", "机制示意", [
            Card("王教授生日是___", 540, 460, 48, at=0, sfx="wood_low"),
            Custom(A.bars, x=540, y=860, at=0, enter="none", w=820, h=360, vmax=20, fmt="{:.0f}%", vsize=38,
                   items=[("3月7日", 4, ACC, 2), ("9月15日", 3, ACC, 3), ("1月2日", 3, ACC, 4), ("……", 3, K.INK3, 5)]),
            Label("没把握，也照样说出口", 540, 1180, 44, at=10, fill=K.RED, sfx="rim"),
        ], hits=[(2, "wood_high", 0.6, "柱"), (4, "wood_high", 0.6, "柱")], note="候选分布很平（示意）"),
        quote("它 不是 在 撒谎|是 在 【猜】"),
        Shot(4, "1951年香农做了个游戏：|让人猜下一个字母", "研究证据 · Shannon 1951", [
            Counter(0, 69, 540, 560, 220, at=0, land=4, suffix="%", sub="一段文字里猜中的字母"),
            Pops("T H E _", 540, 920, 110, at=6, step=1),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：129 个字母猜中 89 个（原文一例）"),
        Shot(4, "OpenAI研究者2025年说：|考试只奖励答对", "研究证据 · Kalai 等 2025", [
            Label("答对 +1", 540, 520, 56, at=0, fill=K.GREEN, sfx="ding"),
            Label("说不知道 0", 540, 680, 56, at=2, fill=K.INK3, sfx="wood_low"),
            Label("答错 0", 540, 840, 56, at=4, fill=K.INK3, sfx="wood_low"),
            Pops("那 当然 【瞎猜】", 540, 1050, 80, at=8, step=1),
        ], research=True, note="评测奖励猜测，模型被训练成“应试者”"),
        Shot(4, "敢说“不知道”的模型|答错少了一大截", "研究证据 · OpenAI 2025", [
            Custom(A.bars, x=540, y=820, at=0, enter="none", w=760, h=420, vmax=100,
                   items=[("几乎不弃答", 75, K.RED, 2), ("一半会弃答", 26, K.GREEN, 6)]),
            Label("答错率（SimpleQA）", 540, 470, 40, at=0, fill=K.INK2),
        ], hits=[(2, "rim", 0.9, "75%"), (6, "ding", 0.9, "26%")], research=True,
            note="o4-mini 弃答 1% 错 75%；gpt-5-thinking-mini 弃答 52% 错 26%"),
        slam("幻觉", "流畅 不等于 【正确】", "猜错了|也说得很笃定", size=220),
        Shot(4, "常见质疑：联网就不会错？|能减少，不能消除", "常见质疑", [
            Card("常见质疑", 540, 450, 44, at=0, fill=K.INK2, color=K.PAPER, sfx="wood_low"),
            Label("搜到的来源也可能错", 540, 700, 46, at=2, fill=K.RED, sfx="rim"),
            Label("有些问题本来就没答案", 540, 840, 46, at=6, fill=K.INK2, sfx="wood_high"),
            Label("这是新研究，还在争论", 540, 1000, 42, at=10, fill=ACC, sfx="wood_low"),
        ], note="边界：幻觉只能减少；论文为新研究"),
        tip("让AI给出处|再自己核一遍", "要 【出处】|再 核 一遍", 120),
        end_shot(REFS, None),
    ]
    return episode(8, "llm", "大语言模型", "AI为什么会一本正经地胡说八道？", ACC, shots, REFS,
                   "AI为什么|一本正经【胡说】？",
                   ["对应原书第二十章“大语言模型”；聊天截图、候选词概率均为示意，“王教授”为虚构人物。",
                    "Shannon (1951)：单一受试者逐字母猜测，示例中 129 个字母猜中 89 个（69%）；英文约 1 比特/字母。",
                    "Kalai 等 (2025, arXiv)：主流评测只计准确率，猜测是最优策略；OpenAI 引用 SimpleQA：o4-mini 弃答 1%、错 75%，gpt-5-thinking-mini 弃答 52%、错 26%。属新研究。"],
                   "#AI #大模型")
