"""《局外人》8 讲共用：品牌标题、Episode 构造、片尾与骨架镜头模板。"""

from adler import kit as K
from adler.core import W, Big, Episode, Pops, Rays, Shot, Spark

BRAND = "Vibe知识大赏"
TAGS = "#局外人 #加缪 #存在主义 #读书 #打工人"
NOVEL = "Camus, A. (1942). L'Étranger（《局外人》）."
MYTH = "Camus, A. (1942). Le Mythe de Sisyphe（《西西弗神话》）."
NEXT = {
    1: "02 荒诞：为什么一闲下来，就心慌想刷手机？",
    2: "03 拒绝撒谎：为什么在公司说句真话这么难？",
    3: "04 社会审判：为什么不合群，就会被议论？",
    4: "05 此刻：为什么周末躺了两天，还是很累？",
    5: "06 反抗：为什么看透了工作，还要好好干？",
    6: "07 温柔的冷漠：为什么想通“没人在乎”，反而轻松了？",
    7: "08 西西弗：为什么推不完的石头，也能推得快乐？",
}


def episode(no, key, concept, title, acc, shots, refs, cover_title, notes, tags="", land_shot=2) -> Episode:
    """统一发布标题（Vibe知识大赏｜片名）、话题与封面取景（drop 镜头）。"""
    return Episode(no, key, concept, title, acc, shots, refs=refs, publish_title=f"{BRAND}｜{title}",
                   hashtags=f"{TAGS} {tags}".strip(), cover_title=cover_title, cover_sub=f"加缪《局外人》 · {concept}",
                   cover_shot=3, cover_t=1.6, notes=notes, land_shot=land_shot, beat_punch=0.022).build()


def end_shot(no, refs, tip, care=None, bars=2) -> Shot:
    """片尾：参考资料 + 今晚的小练习 + 下一讲预告（最后一讲为“系列完”）；care 为可选关怀提示。"""
    nxt = NEXT.get(no)

    def draw(g):
        c = g.c
        a = g.p(0, 0.5)
        K.text(c, "参考资料", W / 2, 420, 46, "serif_black", K.INK, a)
        K.seg(c, W / 2 - 60, 474, W / 2 + 60, 474, g.acc, 6, a)
        y = 540
        for i, r in enumerate(refs):
            ai = g.p(0.5 + i * 0.5, 0.5)
            for ln in K.wrap_lines(r, 30, 920, "sans_medium"):
                K.text(c, ln, W / 2, y, 30, "sans_medium", K.INK2, ai)
                y += 44
            y += 16
        ap = g.p(2, 0.5)
        K.text(c, "今晚试试", W / 2, max(800, y + 30), 32, "sans_medium", K.INK3, ap)
        ty = max(800, y + 30)
        for j, ln in enumerate(tip.split("|")):
            K.text(c, ln, W / 2, ty + 66 + j * 64, 50, "serif_black", g.acc, ap)
        an = g.p(4, 0.5)
        if nxt:
            K.text(c, "下一讲", W / 2, 1060, 32, "sans_medium", K.INK3, an)
            head, tail = nxt.split("：", 1)
            K.text(c, head, W / 2, 1116, 44, "serif_black", K.INK, an)
            size = min(46.0, 46 * 920 / max(1.0, K.text_w(tail, 46, "serif_black")))
            K.text(c, tail, W / 2, 1176, size, "serif_black", g.acc, an)
        else:
            K.text(c, "加缪《局外人》 · 8讲 完", W / 2, 1100, 52, "serif_black", g.acc, an)
            K.text(c, "感谢观看", W / 2, 1170, 34, "sans_medium", K.INK2, an)
        if care:
            K.text(c, care, W / 2, 1256, 28, "sans_medium", K.INK2, g.p(5, 0.5))

    return Shot(bars, "", "参考资料", [], draw=draw, note="参考资料、小练习与下一讲预告",
                hits=[(0, "cymbal", 0.5, "片尾落版"), (4 * bars, "kick", 0.55, "原曲最后一击")])


def hook(words, els, hits=(), size=92, draw=None, note="钩子：问题砸出"):
    """0–4 秒：问题逐词砸出（上方），情境道具同时登场（下方），字幕留空。"""
    return Shot(2, "", "灵魂拷问", [Pops(words, 540, 520, size, at=0, step=1)] + list(els),
                hits=[(0, "kick", 0.7, "开场")] + list(hits), punch=0.025, flashes=[0], draw=draw, note=note)


def drop(concept, sub, text, chips, size=170):
    """17.14 秒 drop：概念砸下（光束、光晕、扫光、星光），第 3 拍星光，第 6 拍起三个关键词逐个弹出。"""
    return Shot(4, text, "原书 · 核心概念", [
        Big(concept, 540, 600, size, at=0, sfx="kick", sub=sub, rays=True, glow=True, shine=True, spark=True,
            note="概念落版（音乐 drop）"),
        Spark(540, 600, at=3, sfx="wood_high"),
        Pops(chips, 540, 1000, 64, at=6, step=2, gap=30),
    ], punch=0.035, flashes=[0], shake=[0], note="drop：概念砸下，关键词弹出")


def quote(word, words, size=200):
    """2 小节金句：一个词砸下，第 1 拍起补一句（字幕留空）。"""
    return Shot(2, "", "金句", [Big(word, 540, 600, size, at=0, sfx="kick", glow=True, spark=True),
                                Pops(words, 540, 980, 76, at=1, step=1)],
                punch=0.03, shake=[0], note=f"金句：{word}")


def payoff(text, words, els=(), tag="加缪的回答"):
    """38 小节回报：光束 + 口诀逐词砸出 + 掌声星光。"""
    return Shot(2, text, tag, [Rays(540, 760, 520, at=0, alpha=0.2)] + list(els)
                + [Pops(words, 540, 560, 96, at=0, step=1), Spark(540, 560, at=6, sfx="clap")],
                text_beat=0, punch=0.025, note="回报")


def crowd(x, y, n=5, s=220, spread=420, face_to=None, at=0, moods=("calm", "smile", "flat"), **kw):
    """一排他人剪影（随呼吸起伏）；face_to 为元素坐标系中众人朝向的 x。"""
    from adler.core import Custom
    kw.setdefault("enter", "fade")
    return Custom(lambda c, g, t, d: K.crowd(c, 0, 0, n, s, g.t, spread=spread, face_to=face_to, moods=moods),
                  x=x, y=y, at=at, **kw)
