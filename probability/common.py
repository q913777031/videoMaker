"""《了不起的概率思维》系列共用：品牌标题、参考资料、Episode 构造。"""

from adler.core import Episode

BRAND = "Vibe知识大赏"
BOOK = "项舒杨（2026）.《了不起的概率思维：从贝叶斯到大语言模型》. 中国纺织出版社."
TAGS = "#了不起的概率思维 #概率 #思维方式 #读书 #打工人"


NEON_ACC = ["#38C6FF", "#FF4D8D", "#B47CFF", "#FFB23D", "#FF7A45", "#2FF3D0", "#7CFF5A", "#6E8BFF"]


def neon_acc(no: int, paper: str) -> str:
    """本讲强调色：霓虹主题取霓虹色板，纸片主题保持原色。"""
    import adler.kit as K
    return NEON_ACC[(no - 1) % len(NEON_ACC)] if K.NEON else paper


def episode(no, key, concept, title, acc, shots, refs, cover_title, notes, tags="", land_shot=2) -> Episode:
    """统一发布标题（Vibe知识大赏｜片名）、话题与封面取景（drop 镜头）；霓虹主题下强调色换成霓虹色。"""
    acc = neon_acc(no, acc)
    return Episode(no, key, concept, title, acc, shots, refs=refs, publish_title=f"{BRAND}｜{title}",
                   hashtags=f"{TAGS} {tags}".strip(), cover_title=cover_title, cover_sub=f"概率思维 · {concept}",
                   cover_shot=3, cover_t=1.6, notes=notes, land_shot=land_shot, beat_punch=0.022).build()


# ---------------------------------------------------------------- 留存骨架的固定镜头
# 小节：提问 2 · 游戏 4 · 揭晓 2 | drop 4 · 机制 4 · 金句 4 | 证据 4 · 证据 4 · 证据 4 · 重击 2 | 质疑 4 · 小方法 2 · 片尾 2

from adler.core import Big, Pops, Rays, Shot, Spark  # noqa: E402


def ask(words, els, hits=(), size=92, note="互动提问：抛出问题", y=470):
    """0–4 秒：问题逐词砸出（上方），道具同时登场（下方）；字幕留空。"""
    return Shot(2, "", "互动提问", [Pops(words, 540, y, size, at=0, step=1)] + list(els),
                hits=[(0, "kick", 0.7, "开场")] + list(hits), punch=0.025, flashes=[0], note=note)


def drop(concept, sub, text, chips, size=170):
    """17.14 秒 drop：概念砸下（光束、光晕、扫光、星光），第 3 拍星光，第 6 拍起三个关键词逐个弹出。"""
    return Shot(4, text, "原书 · 核心概念", [
        Big(concept, 540, 600, size, at=0, sfx="kick", sub=sub, rays=True, glow=True, shine=True, spark=True,
            note="概念落版（音乐 drop）"),
        Spark(540, 600, at=3, sfx="wood_high"),
        Pops(chips, 540, 1000, 64, at=6, step=2, gap=30),
    ], punch=0.035, flashes=[0], shake=[0], note="drop：概念砸下，关键词弹出")


def quote(words, els=(), size=100, note="金句"):
    """纯金句镜头（字幕留空）：短语每 2 拍一行砸出，末拍闪白。"""
    return Shot(4, "", "一句话", [Pops(words, 540, 780, size, at=0, step=2, gap=30)] + list(els),
                punch=0.02, flashes=[12], note=note)


def slam(word, words, text, size=200):
    """2 小节重击：一个词砸下，第 2 拍起补一句短语。"""
    return Shot(2, text, "原书 · 大意", [Big(word, 540, 640, size, at=0, sfx="kick", glow=True, spark=True),
                                       Pops(words, 540, 1000, 80, at=2, step=1)],
                text_beat=0, punch=0.03, shake=[0], note=f"{word}砸下")


def tip(text, words, size=110):
    """回报：今晚就能做的小动作，口诀逐词砸出 + 光束 + 掌声星光。"""
    return Shot(2, text, "小方法", [Rays(540, 760, 520, at=0, alpha=0.2), Pops(words, 540, 760, size, at=0, step=1, gap=30),
                                   Spark(540, 760, at=5, sfx="clap")], text_beat=0, punch=0.025, note="小方法口诀")


# ---------------------------------------------------------------- 霓虹赌桌：下注开场

from adler.core import Custom  # noqa: E402

from . import art as _A  # noqa: E402


def chip_hits(chips, gain=0.8):
    """筹码落桌音效：每个筹码落定拍一下木块高音（落定帧 = 拍点）。"""
    return [(b, "wood_high", gain, f"押注·{i + 1}") for i, (b, _) in enumerate(chips)]


def bet_shot(text, question, zones, chips, tag="互动下注", note="下注：押哪个", qsize=80, close=12, y=950):
    """4 小节下注镜头：问题逐词砸出（第 0 拍起），下注区第 2 拍起逐个闪亮，筹码按 chips 落桌，第 close 拍封盘（闪白 + 震屏）。"""
    hits = [(0, "tom", 0.8, "开盘")] + chip_hits(chips) + [(close, "kick", 0.9, "封盘")]
    return Shot(4, text, tag, [
        Pops(question, 540, 470, qsize, at=0, step=1),
        Custom(_A.bet, x=540, y=y, at=0, enter="none", zones=zones, b0=2, chips=chips, close=close),
    ], hits=hits, flashes=[close], shake=[(close, 12.0)], punch=0.025, note=note)


def settled(chips):
    """把上一镜的筹码改成“镜头开始前已落定”（用于揭晓镜头）。"""
    return [(b - 40, z) for b, z in chips]
