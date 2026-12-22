"""《你刚刚记错了一个词》专用元件：背面朝上的词卡、逐拍翻词、选项卡、回放表、联想网、补洞拼图、实验答卷。"""

import math

import skia

from adler import core, fx
from adler import kit as K
from engine import gfx
from scarcity import art as S
from engine.gfx import clamp01, ease_in_out, ease_out

WORDS = ["床", "枕头", "熬夜", "做梦", "被子", "打鼾", "午休", "哈欠", "闹钟", "疲倦"]
LURE = "睡觉"
FONT = "serif_black"


def card_back(c, x, y, w, h, color, rot=0.0, q=True):
    """背面朝上的词卡：强调色底 + 内框 + 问号。"""
    with K.at(c, x, y, rot):
        K.card(c, 0, 0, w, h, color, 1, r=w * 0.12)
        K.rr_stroke(c, 0, 0, w * 0.84, h * 0.88, w * 0.08, K.tint(color, 0.45), 4)
        if q == "corner":              # 叠放时只露出左侧，问号放在左上角
            K.text(c, "?", -w * 0.27, -h * 0.3, w * 0.34, "black", K.PAPER)
        elif q:
            K.text(c, "?", 0, 0, w * 0.62, "black", K.PAPER)


def fan(c, g, el_t, d):
    """十张背面朝上的卡扇形排开，随拍依次抬起。"""
    n = len(WORDS)
    for i in range(n):
        k = ease_out(clamp01((el_t - i * 0.05) / 0.35))
        if k <= 0:
            continue
        a = (i - (n - 1) / 2) * 5.6 * k
        r = 900
        x = r * math.sin(math.radians(a))
        y = r * (1 - math.cos(math.radians(a))) - 26 * g.pulse(6) * (i % 2)
        card_back(c, x, y, 190, 270, K.shade(g.acc, 0.12) if i % 2 else g.acc, a, "corner")


def flip_words(c, g, el_t, d):
    """每拍翻出一个词（独占画面中央），下方圆点记进度；第 10 拍起整叠翻回背面。"""
    n = len(WORDS)
    i = -1
    while i + 1 < n and g.since(i + 1) >= 0:
        i += 1
    w, h = 640, 440
    for j in (2, 1):
        card_back(c, 12 * j, 14 * j, w, h, K.shade(g.acc, 0.1 * j), 1.5 * j, False)
    if g.since(n) >= 0:
        card_back(c, 0, 0, w, h, g.acc, 0, False)
        return
    dt = g.since(i)
    k = clamp01(dt / 0.12)
    c.save()
    c.scale(max(0.05, 0.25 + 0.75 * ease_out(k)), 1 + 0.05 * (1 - k))
    K.card(c, 0, 0, w, h, K.PAPER, 1, r=44)
    K.text(c, WORDS[i], 0, 0, 210, FONT, K.INK)
    c.restore()
    for j in range(n):
        K.dot(c, (j - (n - 1) / 2) * 56, 330, 15 if j == i else 11, g.acc if j <= i else K.LINE)


def options(c, g, el_t, d):
    """两张选项卡“有 / 没有”，倒计时期间随拍交替抬头。"""
    for j, (txt, col) in enumerate((("有", K.HERO), ("没有", K.RED))):
        st = fx.word_pop(g.since(d.get("b0", 3)))
        if st is None:
            continue
        a, s, _ = st
        span = max(1e-6, g.b(1) - g.b(0))
        on = int(max(0, g.t) // span) % 2 == j
        with K.at(c, (j - 0.5) * 420, -14 * g.pulse(5) if on else 0, 0, s * (1.04 if on else 1)):
            K.card(c, 0, 0, 370, 220, col, a, r=40)
            K.text(c, txt, 0, 0, 104, FONT, K.PAPER, a)


def replay(c, g, el_t, d):
    """回放表：每拍翻开两个词，第 5 拍在末尾亮出“睡觉 0 次”。"""
    cw, ch, gx, gy = 280, 170, 24, 24
    for i, w in enumerate(WORDS):
        r, col = divmod(i, 3)
        x, y = (col - 1) * (cw + gx), (r - 1.5) * (ch + gy)
        k = clamp01(g.since(i // 2) / 0.16 - (i % 2) * 0.4)
        if k <= 0:
            card_back(c, x, y, cw, ch, g.acc, 0, False)
            continue
        c.save()
        c.translate(x, y)
        c.scale(0.2 + 0.8 * ease_out(k), 1)
        K.card(c, 0, 0, cw, ch, K.PAPER, 1, r=26)
        K.text(c, w, 0, 0, 84, FONT, K.INK)
        c.restore()
    x, y, w = (cw + gx) / 2, 1.5 * (ch + gy), 2 * cw + gx
    K.rr_stroke(c, x, y, w, ch, 26, K.RED, 5, 0.6, (16, 12))
    st = fx.word_pop(g.since(5))
    if st:
        a, s, _ = st
        with K.at(c, x, y, 0, s):
            K.card(c, 0, 0, w, ch, K.RED, a, r=26)
            K.text(c, f"{LURE}：0 次", 0, 0, 84, FONT, K.PAPER, a)


def web(c, g, el_t, d):
    """联想网：十个词环绕，连线依次汇向中心，“睡觉”随之被点亮。"""
    n = len(WORDS)
    pts = [(390 * math.sin(i * math.tau / n), -385 * math.cos(i * math.tau / n)) for i in range(n)]
    lit = 0.0
    for i, (x, y) in enumerate(pts):
        k = clamp01((el_t - 0.15 - i * 0.16) / 0.4)
        lit += k / n
        K.seg(c, x, y, 0, 0, g.acc2, 8, 0.85, ease_in_out(k))
    fx.glow(c, 0, 0, 330, g.acc2, 0.55 * lit + 0.15 * g.pulse(5) * lit)
    for w, (x, y) in zip(WORDS, pts):
        K.card(c, x, y, 176, 104, K.PAPER, 1, r=26)
        K.text(c, w, x, y, 56, FONT, K.INK)
    with K.at(c, 0, 0, 0, 0.75 + 0.3 * lit + 0.05 * g.pulse(6)):
        K.card(c, 0, 0, 300, 170, K.mix(K.INK3, K.RED, lit), 1, r=40)
        K.text(c, LURE, 0, 0, 104, FONT, K.PAPER)


def _room(c, s):
    """卧室夜景（边长 s 的正方形，中心为原点），作为一段“记忆”。"""
    K.rr(c, 0, 0, s, s, 0, "#46587F")
    K.rr(c, -s * 0.2, -s * 0.2, s * 0.4, s * 0.38, 12, "#1F2A4A")
    K.dot(c, -s * 0.13, -s * 0.25, s * 0.07, "#F6E3A1")
    for x, y in ((-0.3, -0.3), (-0.26, -0.13), (-0.06, -0.12)):
        K.star(c, s * x, s * y, s * 0.018, "#F6E3A1")
    K.rr_stroke(c, -s * 0.2, -s * 0.2, s * 0.4, s * 0.38, 12, K.PAPER, 10)
    K.rr(c, 0, s * 0.43, s, s * 0.16, 0, "#8A6B52")
    K.rr(c, -s * 0.02, s * 0.27, s * 0.8, s * 0.2, 20, K.PAPER)
    K.rr(c, s * 0.08, s * 0.28, s * 0.6, s * 0.19, 20, "#C9785A")
    K.rr(c, -s * 0.31, s * 0.15, s * 0.2, s * 0.1, 18, "#F2E8D8")
    K.seg(c, s * 0.36, -s * 0.12, s * 0.36, s * 0.16, K.DARK, 10)
    K.poly(c, [(s * 0.28, -s * 0.1), (s * 0.44, -s * 0.1), (s * 0.4, -s * 0.25), (s * 0.32, -s * 0.25)], "#F1C66B")


def _cat(c, x, y, s):
    """蜷着的猫（大脑补进记忆里的假细节）。"""
    p = K.paint("#F0E2CC")
    c.drawOval(skia.Rect.MakeXYWH(x - s * 0.5, y - s * 0.22, s, s * 0.52), p)
    K.dot(c, x - s * 0.34, y - s * 0.16, s * 0.23, "#F0E2CC")
    for k in (-1, 1):
        ex = x - s * 0.34 + k * s * 0.13
        K.poly(c, [(ex - s * 0.09, y - s * 0.3), (ex + s * 0.09, y - s * 0.3), (ex + k * s * 0.03, y - s * 0.5)], "#F0E2CC")
        K.seg(c, ex - s * 0.04, y - s * 0.16, ex + s * 0.04, y - s * 0.16, K.INK, 5)


def puzzle(c, g, el_t, d):
    """拼图：九块记忆里缺了中间偏右一块（虚线洞），第 4 拍大脑自己补进一块，带着原本没有的猫。"""
    s, n = 660, 3
    q = s / n
    hole = (1, 1)
    K.card(c, 0, 0, s + 50, s + 50, K.PAPER, 1, r=26)
    for r in range(n):
        for col in range(n):
            x, y = (col - 1) * q, (r - 1) * q
            k = clamp01((el_t - (r * n + col) * 0.05) / 0.3)
            if k <= 0:
                continue
            if (col, r) == hole:
                K.rr(c, x, y, q - 8, q - 8, 12, "#E9E0D0")
                K.rr_stroke(c, x, y, q - 20, q - 20, 12, K.INK3, 5, 1, (14, 10))
                K.text(c, "?", x, y, 120, "black", K.INK3, 1 - clamp01(g.since(4) / 0.1))
                continue
            c.save()
            c.translate(0, -60 * (1 - ease_out(k)))
            c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - q / 2 + 3, y - q / 2 + 3, q - 6, q - 6), 10, 10), doAntiAlias=True)
            _room(c, s)
            c.restore()
    dt = g.since(4)
    if dt >= 0:
        x, y = (hole[0] - 1) * q, (hole[1] - 1) * q
        with K.at(c, x, y, 0, 1 + 0.5 * (1 - ease_out(clamp01(dt / 0.2)))):
            K.rr(c, 0, 0, q + 6, q + 6, 14, K.RED)
            K.rr(c, 0, 0, q - 14, q - 14, 10, "#46587F")
            _cat(c, 8, 20, 170)


def sheets(c, g, el_t, d):
    """十张答卷，其中四张依次翻红（对应 40% 的示意）。"""
    for i in range(10):
        r, col = divmod(i, 5)
        x, y = (col - 2) * 160, (r - 0.5) * 176
        k = clamp01((el_t - i * 0.05) / 0.3)
        if k <= 0:
            continue
        on = i < 4 and g.since(5 + i) >= 0
        s = ease_out(k) * (1 + 0.25 * (1 - clamp01(g.since(5 + i) / 0.25)) if on else 1)
        with K.at(c, x, y, 0, s):
            K.card(c, 0, 0, 130, 150, K.RED if on else K.PAPER, 1, r=14)
            if on:
                K.text(c, LURE, 0, 0, 50, FONT, K.PAPER)
            else:
                for j in range(4):
                    K.seg(c, -42, -42 + j * 28, 42 - (j % 2) * 24, -42 + j * 28, K.LINE, 7)


def big_memo(c, g, el_t, d):
    """放大的待办便签（scarcity.art.memo）。"""
    with K.at(c, 0, 0, -2, 1.35):
        S.memo(c, g, el_t, d)


def source(c, g, el_t, d):
    K.text(c, d["text"], 0, 0, 28, "sans_medium", K.INK2)


# ---------------------------------------------------------------- 页眉与封面

def header(c, ep, shot, T, g):
    """页眉：揭晓概念（第 14 小节）之前以“？？？”代替概念名。"""
    a = clamp01((T - 0.3) / 0.6)
    if a <= 0:
        return
    K.text(c, core.SERIES["name"], 72, 196, 30, "sans_medium", K.INK2, a, "left")
    known = T >= ep.shots[6].t0 + 0.01
    K.text(c, ep.concept if known else "？？？", 72, 246, 38, FONT, ep.accent, a, "left")
    if shot.tag:
        w = K.text_w(shot.tag, 28, "sans_medium") + 44
        with K.fade(c, a * ease_out(clamp01(g.t / 0.4))):
            K.rr(c, core.W - 72 - w / 2, 246, w, 50, 25, K.PAPER)
            K.rr_stroke(c, core.W - 72 - w / 2, 246, w, 50, 25, core.tag_color(shot.tag, ep), 3)
            K.text(c, shot.tag, core.W - 72 - w / 2, 246, 28, "sans_medium", core.tag_color(shot.tag, ep))


def cover(ep, path):
    """封面：上方大标题，下方一叠背面朝上的词卡与一张翻开的问号；不剧透答案。"""
    W, H = core.W, core.H
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    c = surf.getCanvas()
    c.drawImage(core.bg_image(ep.accent), 0, 0)
    fx.rays(c, W / 2, 1200, 1000, ep.accent2, 0, 18, 0.24)
    fx.glow(c, W / 2, 1200, 640, ep.accent2, 0.4)
    lines = ep.cover_title.split("|")
    for i, ln in enumerate(lines):
        gfx.draw_rich(c, ln, W / 2, 440 + i * 210, 168, FONT, K.INK, K.RED, 1.0, shadow=(6, 10, 10, K.SHADOW))
    n = len(WORDS)
    for i in [j for j in range(n) if j != 6] + [6]:      # 被抽出的红卡最后画，压在最上层
        a = (i - (n - 1) / 2) * 5.2
        x = W / 2 + 900 * math.sin(math.radians(a))
        y = 1130 + 900 * (1 - math.cos(math.radians(a))) - (150 if i == 6 else 0)
        card_back(c, x, y, 230, 330, K.RED if i == 6 else K.shade(ep.accent, 0.12) if i % 2 else ep.accent, a,
                  True if i == 6 else "corner")
    K.rr(c, W / 2, 1530, 760, 120, 60, K.INK)
    K.text(c, ep.cover_sub, W / 2, 1530, 58, FONT, K.PAPER)
    surf.makeImageSnapshot().save(path, skia.kPNG)
