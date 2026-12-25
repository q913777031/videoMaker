"""《了不起的概率思维》系列专用元件：天气 App 卡片、雨伞。坐标以元素中心为原点。"""

import math

import skia

from adler import fx
from adler import kit as K
from engine.gfx import clamp01, ease_in, ease_out, ease_out_back

GROUND_Y = 1130
RAIN = "#4F86B8"


def ground(g):
    K.ground(g.c, GROUND_Y)


def umbrella(c, x, y, s, color=RAIN, alpha=1.0, rot=0.0):
    """收拢前的撑开雨伞：半圆伞面 + 伞柄弯钩。"""
    with K.at(c, x, y, rot):
        p = skia.Path()
        p.addArc(skia.Rect.MakeXYWH(-s * 0.5, -s * 0.42, s, s * 0.84), 180, 180)
        p.close()
        c.drawPath(p, K.paint(color, alpha))
        K.seg(c, 0, 0, 0, s * 0.5, K.INK, s * 0.045, alpha)
        hook = skia.Path()
        hook.addArc(skia.Rect.MakeXYWH(-s * 0.12, s * 0.42, s * 0.12, s * 0.14), 0, 180)
        c.drawPath(hook, K.paint(K.INK, alpha, stroke=s * 0.045))


def _rain(c, g, s, alpha):
    """云下的雨滴：沿斜线循环下落。"""
    for i in range(5):
        ph = (g.t * 1.6 + i * 0.37) % 1.0
        x = -s * 0.32 + i * s * 0.16 - ph * s * 0.06
        y = s * 0.18 + ph * s * 0.38
        K.seg(c, x, y, x - s * 0.03, y + s * 0.08, RAIN, s * 0.03, alpha * (1 - ph))


def weather(c, g, el_t, d):
    """天气 App 卡片：云 + 雨滴 + “降水概率 70%”；flip 拍起云淡出、太阳弹出并放光（“结果没下雨”），
    stamp 拍起盖一个红色“报错了？”的印章。"""
    w, h = 560, 640
    K.card(c, 0, 0, w, h, K.PAPER, 1, r=48, accent=RAIN)
    K.text(c, "明天 · 白天", 0, -h / 2 + 80, 40, "sans_medium", K.INK2)
    flip = d.get("flip")
    k = clamp01(g.since(flip) / 0.35) if flip is not None else 0.0
    cy = -70
    if k < 1:
        K.icon(c, "cloud", 0, cy, 240 * (1 - 0.3 * k), "#8FA3B5", 1 - k, 0.6)
        _rain(c, g, 240, 1 - k)
    if k > 0:
        fx.glow(c, 0, cy, 200, K.GOLD, 0.35 * k + 0.12 * g.pulse(5))
        K.icon(c, "sun", 0, cy, 220 * (0.6 + 0.4 * ease_out(k)), K.GOLD, k, 0.6, g.t * 20)
    K.text(c, "降水概率", 0, 135, 42, "sans_medium", K.INK2)
    K.text(c, "70%", 0, 230, 120, "black", RAIN)
    stamp = d.get("stamp")
    if stamp is not None and g.since(stamp) >= 0:
        ks = clamp01(g.since(stamp) / 0.16)
        with K.at(c, 165, -20, -12, 1.6 - 0.6 * ease_in(ks)):
            K.rr(c, 0, 0, 270, 100, 18, K.PAPER, 0.85 * ks)
            K.rr_stroke(c, 0, 0, 270, 100, 18, K.RED, 9, ks)
            K.text(c, "报错了？", 0, 0, 56, "serif_black", K.RED, ks)


# ---------------------------------------------------------------- 互动小游戏

def countdown(c, g, el_t, d):
    """倒计时：从 n 数到 1，每个数占 step 拍，外圈随真实时间收缩；结束拍弹出 end_text 红牌。"""
    n0, step = d.get("n", 3), d.get("step", 2)
    b0 = d.get("b0", 0)
    b_end = b0 + n0 * step
    if g.since(b_end) >= 0:
        dt = g.since(b_end)
        sc = 1 + 0.5 * (1 - ease_out(clamp01(dt / 0.2)))
        txt = d.get("end_text", "时间到！")
        w = K.text_w(txt, 80, "serif_black") + 120
        with K.at(c, 0, 0, -4, sc):
            K.rr(c, 0, 0, w, 140, 70, K.RED)
            K.text(c, txt, 0, 0, 80, "serif_black", K.PAPER)
        return
    if g.since(b0) < 0:
        return
    span = max(1e-6, g.b(b0 + step) - g.b(b0))
    n = n0 - int(max(0, min(n0 - 1, g.since(b0) // span)))
    k = clamp01(g.since(b0) / max(1e-6, g.b(b_end) - g.b(b0)))
    r = d.get("r", 92)
    K.dot(c, 0, 0, r, K.PAPER)
    K.ring(c, 0, 0, r, K.LINE, 14)
    K.ring(c, 0, 0, r, K.RED if n == 1 else g.acc, 14, 1, 1 - k)
    sc = 1 + 0.35 * (1 - ease_out(clamp01(g.since(b0 + (n0 - n) * step) / 0.18)))
    with K.at(c, 0, 0, 0, sc):
        K.text(c, str(n), 0, 0, r * 1.3, "black", K.RED if n == 1 else K.INK)


def options(c, g, el_t, d):
    """选项卡：items [文字...] 第 b0+i 拍依次弹出（横排）；pick 拍起正确项 right 放大发光并打勾，其余变暗。"""
    items = d["items"]
    n = len(items)
    w = d.get("w", 280)
    gap = d.get("gap", 30)
    right = d.get("right", 0)
    picked = g.since(d.get("pick", 999)) >= 0
    for j, txt in enumerate(items):
        x = (j - (n - 1) / 2) * (w + gap)
        st = fx.word_pop(g.since(d.get("b0", 0) + j))
        if st is None:
            continue
        a, s_, _ = st
        sc = s_
        if picked:
            sc *= 1.12 if j == right else 0.9
            a *= 1 if j == right else 0.4
            if j == right:
                fx.glow(c, x, 0, w, K.GOLD, 0.35 + 0.2 * g.pulse(5))
        col = d.get("colors", [g.acc] * n)[j]
        with K.at(c, x, 0, (-3, 2, -2, 3)[j % 4], sc):
            K.card(c, 0, 0, w, d.get("h", 220), col, a, r=30)
            size = min(d.get("size", 76), d.get("size", 76) * (w - 40) / max(1, K.text_w(txt, d.get("size", 76), "black")))
            K.text(c, txt, 0, 0, size, "black", K.PAPER, a)
        if picked and j == right:
            k = clamp01(g.since(d["pick"]) / 0.3)
            K.icon(c, "check", x + w / 2 - 20, -d.get("h", 220) / 2 + 10, 100 * (0.6 + 0.4 * ease_out(k)), K.GREEN, k, 0.5)


# ---------------------------------------------------------------- 图示

def dots(c, g, el_t, d):
    """点阵（人 / 天 / 次）：n 个点按 cols 列排开，第 b0 拍起逐行淡入；
    groups [(拍, 起始序号, 个数, 颜色)] 在该拍把对应点染色并弹一下；box [(拍, 起, 个数, 文字)] 画虚线框标注。"""
    n, cols = d["n"], d["cols"]
    r = d.get("r", 10)
    gap = d.get("gap", 2.6 * r)
    rows = (n + cols - 1) // cols
    x0 = -(cols - 1) * gap / 2
    y0 = -(rows - 1) * gap / 2
    base = d.get("color", K.LINE)
    fill = [base] * n
    pop = [0.0] * n
    for b, i0, cnt, col in d.get("groups", ()):
        dt = g.since(b)
        if dt < 0:
            continue
        for i in range(i0, min(n, i0 + cnt)):
            fill[i] = col
            pop[i] = max(pop[i], 1 - clamp01(dt / 0.35))
    appear = d.get("b0", 0)
    for i in range(n):
        rw, cl = divmod(i, cols)
        a = clamp01((g.since(appear) - rw * d.get("row_dt", 0.02)) / 0.25)
        if a <= 0:
            continue
        x, y = x0 + cl * gap, y0 + rw * gap
        rr = r * (1 + 0.6 * pop[i])
        if d.get("shape") == "fig":
            K.dot(c, x, y - rr * 0.55, rr * 0.45, fill[i], a)
            K.rr(c, x, y + rr * 0.35, rr * 1.1, rr * 1.0, rr * 0.4, fill[i], a)
        else:
            K.dot(c, x, y, rr, fill[i], a)
    for b, i0, cnt, txt in d.get("box", ()):
        k = clamp01(g.since(b) / 0.35)
        if k <= 0:
            continue
        r0, r1 = i0 // cols, (i0 + cnt - 1) // cols
        c0 = i0 % cols if r0 == r1 else 0
        c1 = (i0 + cnt - 1) % cols if r0 == r1 else cols - 1
        bx = x0 + (c0 + c1) / 2 * gap
        by = y0 + (r0 + r1) / 2 * gap
        bw = (c1 - c0) * gap + 2.4 * r
        bh = (r1 - r0) * gap + 2.4 * r
        K.rr_stroke(c, bx, by, bw, bh, r, K.RED, 5, k, dash=(14, 8))
        if txt:
            K.pill(c, bx, by - bh / 2 - 34, txt, 32, K.RED, K.PAPER, k)


def bars(c, g, el_t, d):
    """柱状图：items [(标签, 数值, 颜色, 入场拍)]，柱子在入场拍起 0.5 秒长到位并标数值；vmax 为满高；fmt 数值格式。"""
    items = d["items"]
    w, h = d.get("w", 760), d.get("h", 460)
    n = len(items)
    bw = d.get("bw", min(160, w / n * 0.6))
    vmax = d.get("vmax", max(it[1] for it in items))
    base = h / 2
    K.seg(c, -w / 2, base, w / 2, base, K.INK2, 6)
    if d.get("ref") is not None:
        y = base - h * d["ref"] / vmax
        K.seg(c, -w / 2, y, w / 2, y, K.INK3, 4, 0.8)
        if d.get("ref_label"):
            K.text(c, d["ref_label"], w / 2 - 10, y - 30, 30, "sans_medium", K.INK3, 0.9, "right")
    for i, item in enumerate(items):
        lab, v, col, b = item[:4]
        x = -w / 2 + (i + 0.5) * w / n
        K.text(c, lab, x, base + 50, d.get("lsize", 36), "sans_medium", K.INK)
        k = ease_out(clamp01(g.since(b) / 0.5))
        if k <= 0:
            continue
        bh = max(6, h * v / vmax) * k
        K.rr(c, x, base - bh / 2, bw, bh, 10, col)
        vt = item[4] if len(item) > 4 else d.get("fmt", "{:.0f}%").format(v * k)
        K.text(c, vt, x, base - bh - 40, d.get("vsize", 46), "black", col, k)


def coin(c, x, y, s, face, alpha=1.0, flip=1.0):
    """硬币：face 为“正”或“反”；flip ∈ [0,1] 为翻面进度（压扁），用于抛起动画。"""
    sy = max(0.05, abs(math.cos(flip * math.pi * 3)))
    with K.at(c, x, y, 0, 1, sy):
        K.dot(c, 0, 0, s / 2, "#C9962E", alpha)
        K.dot(c, 0, 0, s / 2 * 0.82, K.GOLD, alpha)
        if sy > 0.4:
            K.text(c, face, 0, 0, s * 0.48, "serif_black", K.PAPER, alpha)


def coins(c, g, el_t, d):
    """一排硬币：seq 为结果串（“正反…”），第 b0 + i*step 拍抛起落定；cols 换行；ask 拍起末尾出现问号硬币。"""
    seq = d["seq"]
    s = d.get("s", 120)
    cols = d.get("cols", 5)
    gap = s * 1.25
    b0, step = d.get("b0", 0), d.get("step", 1)
    total = len(seq) + (1 if d.get("ask") is not None else 0)
    for i in range(total):
        rw, cl = divmod(i, cols)
        in_row = min(cols, total - rw * cols)
        x = (cl - (in_row - 1) / 2) * gap
        y = rw * gap * 1.05
        if i == len(seq):
            k = clamp01(g.since(d["ask"]) / 0.3)
            if k > 0:
                fx.glow(c, x, y, s * 1.2, K.GOLD, 0.3 + 0.2 * g.pulse(5))
                K.dot(c, x, y, s / 2 * (0.6 + 0.4 * ease_out(k)), g.acc, k)
                K.text(c, "?", x, y, s * 0.6, "black", K.PAPER, k)
            continue
        dt = g.since(b0 + i * step)
        if dt < -0.3:
            continue
        if dt < 0:
            u = 1 + dt / 0.3
            coin(c, x, y - 160 * math.sin(u * math.pi), s, seq[i], u, u)
        else:
            coin(c, x, y, s, seq[i])


def freq_curve(c, g, el_t, d):
    """“正面占比”随抛掷次数变化的折线：确定性伪随机序列（seed），第 b0→b1 拍逐渐画完；虚线为 50%。"""
    import random

    rnd = random.Random(d.get("seed", 7))
    n = d.get("n", 1000)
    heads, ys = 0, []
    for i in range(n):
        heads += rnd.random() < 0.5
        ys.append(heads / (i + 1))
    w, h = d.get("w", 820), d.get("h", 520)
    K.rr(c, 0, 0, w + 60, h + 120, 26, K.PAPER)
    K.seg(c, -w / 2, h / 2, w / 2, h / 2, K.INK2, 5)
    K.seg(c, -w / 2, -h / 2, -w / 2, h / 2, K.INK2, 5)
    ymid = 0
    K.rr_stroke(c, 0, ymid, w, 0.1, 0, K.INK3, 4, 1, dash=(16, 10))
    K.text(c, "50%", -w / 2 - 10, ymid, 30, "sans_medium", K.INK2, 1, "right")
    K.text(c, d.get("xlabel", "抛掷次数 →"), w / 2, h / 2 + 40, 30, "sans_medium", K.INK2, 1, "right")
    p = clamp01(g.span(d.get("b0", 0), d.get("b1", 8)))
    m = max(2, int(n * p))
    path = skia.Path()
    for i in range(m):
        x = -w / 2 + w * math.log(i + 1) / math.log(n)
        y = ymid - (ys[i] - 0.5) * h * 1.6
        y = max(-h / 2, min(h / 2, y))
        (path.lineTo if i else path.moveTo)(x, y)
    c.drawPath(path, K.paint(g.acc, 1, stroke=7))
    K.text(c, f"正面 {ys[m - 1] * 100:.0f}%", w / 2 - 20, -h / 2 + 10, 44, "black", g.acc, 1, "right")


def scatter(c, g, el_t, d):
    """散点图：pts [(x, y)]（0–1 归一）在 b0 起每 step 拍出现一批；line 拍起画趋势线；labels 坐标轴名。"""
    w, h = d.get("w", 760), d.get("h", 560)
    K.rr(c, 0, 0, w + 80, h + 120, 26, K.PAPER)
    K.seg(c, -w / 2, h / 2, w / 2, h / 2, K.INK2, 5)
    K.seg(c, -w / 2, -h / 2, -w / 2, h / 2, K.INK2, 5)
    xl, yl = d.get("labels", ("", ""))
    K.text(c, xl, w / 2, h / 2 + 42, 32, "sans_medium", K.INK2, 1, "right")
    K.text(c, yl, -w / 2 + 10, -h / 2 - 30, 32, "sans_medium", K.INK2, 1, "left")
    pts = d["pts"]
    b0, per = d.get("b0", 0), d.get("per", 0.25)
    for i, (px, py) in enumerate(pts):
        k = clamp01(g.since(b0 + i * per) / 0.25)
        if k <= 0:
            continue
        K.dot(c, -w / 2 + px * w, h / 2 - py * h, 14 * (0.5 + 0.5 * ease_out(k)), g.acc, k)
    if d.get("line") is not None:
        k = clamp01(g.since(d["line"]) / 0.6)
        if k > 0:
            (x0, y0), (x1, y1) = d.get("trend", ((0.05, 0.1), (0.95, 0.9)))
            K.seg(c, -w / 2 + x0 * w, h / 2 - y0 * h, -w / 2 + x1 * w, h / 2 - y1 * h, K.RED, 8, 0.9, ease_out(k))


def report(c, g, el_t, d):
    """体检报告纸：几行指标横线，stamp 拍起出现红色“阳性”印章；scale 整体缩放。"""
    with K.at(c, 0, 0, 0, d.get("scale", 1.0)):
        _report(c, g, d)


def _report(c, g, d):
    w, h = 460, 560
    K.card(c, 0, 0, w, h, K.PAPER, 1, r=18, accent=g.acc)
    K.text(c, d.get("title", "体检报告"), 0, -h / 2 + 70, 48, "serif_black", K.INK)
    for i in range(5):
        y = -h / 2 + 150 + i * 62
        K.seg(c, -w / 2 + 40, y, w / 2 - 140, y, K.LINE, 10)
        K.rr(c, w / 2 - 80, y, 60, 22, 10, K.RED if i == 2 else K.GREEN, 0.8)
    st = d.get("stamp")
    if st is not None and g.since(st) >= 0:
        ks = clamp01(g.since(st) / 0.16)
        with K.at(c, 60, 150, -14, 1.6 - 0.6 * ease_in(ks)):
            K.rr(c, 0, 0, 240, 110, 18, K.PAPER, 0.85 * ks)
            K.rr_stroke(c, 0, 0, 240, 110, 18, K.RED, 9, ks)
            K.text(c, d.get("stamp_text", "阳性"), 0, 0, 64, "serif_black", K.RED, ks)


def phone_screen(c, g, el_t, d):
    """手机屏幕：标题栏 + 若干行消息/新闻（lines [(拍, 文字, 是否高亮)]），每行在其拍弹出。"""
    w, h = d.get("w", 520), d.get("h", 760)
    K.card(c, 0, 0, w, h, K.DARK, 1, r=48)
    K.rr(c, 0, 0, w - 30, h - 30, 36, K.PAPER)
    K.text(c, d.get("title", ""), 0, -h / 2 + 70, 42, "sans_medium", K.INK)
    K.seg(c, -w / 2 + 30, -h / 2 + 112, w / 2 - 30, -h / 2 + 112, K.LINE, 3)
    y = -h / 2 + 190
    for b, txt, hi in d["lines"]:
        st = fx.word_pop(g.since(b))
        if st is None:
            continue
        a, s_, _ = st
        lines = K.wrap_lines(txt, 40, w - 110, "sans_medium")
        bh = 56 * len(lines) + 34
        with K.at(c, 0, y + bh / 2, 0, s_):
            K.rr(c, 0, 0, w - 80, bh, 20, (g.acc if hi else K.LINE), a)
            for j, ln in enumerate(lines):
                K.text(c, ln, 0, -bh / 2 + 45 + j * 56, 40, "sans_medium", K.PAPER if hi else K.INK, a)
        y += bh + 24


def chain(c, g, el_t, d):
    """词链：words [(拍, 词)] 横向依次弹出并用箭头相连；cands [(拍, 词, 概率)] 在最后一个词右侧列出候选及概率条。"""
    words = d["words"]
    gap = d.get("gap", 70)
    size = d.get("size", 64)
    ws = [K.text_w(w, size, "serif_black") + 60 for _, w in words]
    total = sum(ws) + gap * (len(ws) - 1)
    x = -total / 2
    y = d.get("y0", 0)
    for i, ((b, w), bw) in enumerate(zip(words, ws)):
        st = fx.word_pop(g.since(b))
        cx = x + bw / 2
        if st is not None:
            a, s_, _ = st
            if i:
                K.arrow(c, (x - gap + 8, y), (x - 8, y), K.INK2, 7, a, 1, 0, 20)
            with K.at(c, cx, y, 0, s_):
                K.rr(c, 0, 0, bw, size * 1.6, 22, g.acc if i == len(words) - 1 and d.get("hi_last") else K.PAPER, a)
                K.rr_stroke(c, 0, 0, bw, size * 1.6, 22, g.acc, 5, a)
                K.text(c, w, 0, 0, size, "serif_black",
                       K.PAPER if i == len(words) - 1 and d.get("hi_last") else K.INK, a)
        x += bw + gap
    cands = d.get("cands", ())
    for j, (b, w, p) in enumerate(cands):
        k = clamp01(g.since(b) / 0.4)
        if k <= 0:
            continue
        yy = d.get("cy", 240) + j * 110
        K.text(c, w, -300, yy, 54, "serif_black", K.INK, k, "right")
        bw = 460 * p * ease_out(k)
        K.rr(c, -260 + bw / 2, yy, max(8, bw), 64, 14, g.acc if j == 0 else K.INK3, k)
        K.text(c, f"{p * 100:.0f}%", -230 + bw, yy, 42, "black", g.acc if j == 0 else K.INK2, k, "left")


def chocolate(c, x, y, s, alpha=1.0, rot=0.0):
    """巧克力板：深棕底 + 3×2 方格，右上角撕开一角锡纸。"""
    with K.at(c, x, y, rot):
        K.rr(c, 0, 0, s, s * 0.62, s * 0.06, "#5A3424", alpha)
        for i in range(3):
            for j in range(2):
                K.rr(c, (i - 1) * s * 0.3, (j - 0.5) * s * 0.27, s * 0.25, s * 0.22, s * 0.03, "#7A4A33", alpha)
        K.poly(c, [(s * 0.2, -s * 0.31), (s * 0.5, -s * 0.31), (s * 0.5, -s * 0.05)], "#D8D8D8", alpha)


# ---------------------------------------------------------------- 霓虹赌桌：下注开场

BET_COLS = ["#FF3FA8", "#38F3FF", "#FFC83D"]
CHIP_COLS = ["#FF4D6D", "#3D7BFF", "#FFC83D", "#3DFFA0"]


def _flick(dt: float) -> float:
    """灯管点亮：前 0.35 秒闪两下再常亮；dt<0 为灭。"""
    if dt < 0:
        return 0.0
    if dt > 0.35:
        return 1.0
    return (0.9, 0.15, 1.0, 0.3, 1.0, 1.0, 1.0)[int(dt / 0.05)]


def _neon_rr(c, w, h, r, color, a, width=8.0):
    if a <= 0:
        return
    rect = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), r, r)
    c.drawRRect(rect, K.paint(color, 0.5 * a, width * 3, width * 2.2))
    c.drawRRect(rect, K.paint(color, a, width, width * 0.4))
    c.drawRRect(rect, K.paint(K.mix(color, "#FFFFFF", 0.6), a, width * 0.4))


def _neon_text(c, s, x, y, size, color, a):
    if a <= 0:
        return
    K.text(c, s, x, y, size, "black", color, 0.5 * a, glow=(color, size * 0.4))
    K.text(c, s, x, y, size, "black", K.mix(color, "#FFFFFF", 0.5), a, glow=(color, size * 0.12))


def _chip(c, x, y, s, color, a=1.0):
    K.dot(c, x, y + s * 0.09, s * 0.5, "#000000", 0.45 * a)
    K.dot(c, x, y, s * 0.5, color, a)
    for i in range(8):
        ang = i * math.pi / 4
        K.dot(c, x + math.cos(ang) * s * 0.4, y + math.sin(ang) * s * 0.4, s * 0.07, "#FFFFFF", 0.9 * a)
    K.ring(c, x, y, s * 0.3, "#FFFFFF", s * 0.05, 0.8 * a)


def bet(c, g, el_t, d):
    """霓虹赌桌：zones 个下注区第 b0+j 拍依次闪亮登场；chips [(拍, 区)] 的筹码在该拍落定（落定帧 = 拍点，之前 0.25 秒从上方坠落）；
    close 拍盖“封盘！”章；pick 拍起 right（序号或序号列表）中奖区金光放大、其余变暗。拍为负表示镜头开始前已发生。"""
    zones = d["zones"]
    n = len(zones)
    W_, H_ = d.get("w", 1000), d.get("h", 580)
    zw = min(330.0, (W_ - 120) / n - 24)
    zh = d.get("zh", 330)
    a0 = clamp01((g.since(d.get("at_table", 0)) + 0.3) / 0.3)
    # 毡面
    c.drawOval(skia.Rect.MakeXYWH(-W_ / 2, -H_ / 2, W_, H_), K.paint("#0A3A2B", 0.95 * a0))
    c.drawOval(skia.Rect.MakeXYWH(-W_ / 2 + 26, -H_ / 2 + 22, W_ - 52, H_ - 44), K.paint("#0F5A40", 0.5 * a0))
    c.drawOval(skia.Rect.MakeXYWH(-W_ / 2, -H_ / 2, W_, H_), K.paint("#FFC83D", 0.75 * a0, 6, 3))
    for i in range(18):                     # 桌沿跑马灯
        ang = i / 18 * math.tau
        on = (i + int(g.t * 8)) % 3 == 0
        px, py = math.cos(ang) * (W_ / 2 + 22), math.sin(ang) * (H_ / 2 + 18)
        K.dot(c, px, py, 8, "#FFC83D" if on else "#5A4410", a0)
        if on:
            fx.glow(c, px, py, 34, "#FFC83D", 0.5 * a0)
    pick = d.get("pick")
    right = d.get("right", 0)
    rights = right if isinstance(right, (list, tuple)) else [right]
    picked = pick is not None and g.since(pick) >= 0
    xs = [(j - (n - 1) / 2) * (zw + 24) for j in range(n)]
    cols = d.get("colors", BET_COLS)
    for j, label in enumerate(zones):
        st = g.since(d.get("b0", 0) + j)
        if st < 0:
            continue
        k = _flick(st)
        sc = ease_out_back(clamp01(st / 0.3))
        col = cols[j % len(cols)]
        if picked:
            win = j in rights
            sc *= 1 + 0.1 * ease_out(clamp01(g.since(pick) / 0.3)) if win else 0.94
            k *= 1.0 if win else 0.35
            if win:
                col = "#FFC83D"
                fx.glow(c, xs[j], 0, zw * 1.1, "#FFC83D", 0.35 + 0.2 * g.pulse(5))
        with K.at(c, xs[j], 0, 0, sc):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-zw / 2, -zh / 2, zw, zh), 26, 26), K.paint("#06261C", 0.7 * k))
            _neon_rr(c, zw, zh, 26, col, k, 7)
            lines = label.split("|")
            size = min(58.0, 58 * (zw - 40) / max(K.text_w(s, 58, "black") for s in lines))
            for i, s in enumerate(lines):
                _neon_text(c, s, 0, -zh * 0.2 + (i - (len(lines) - 1) / 2) * size * 1.15, size, col, k)
    # 筹码
    stacks = [0] * n
    for idx, (b, z) in enumerate(d.get("chips", ())):
        dt = g.since(b)
        i = stacks[z]
        stacks[z] += 1
        if dt < -0.25:
            continue
        x = xs[z] + ((-1) ** i) * (22 + (i // 2) * 30)
        y = zh * 0.26 - (i // 2) * 12
        colr = CHIP_COLS[idx % len(CHIP_COLS)]
        a = 0.45 if picked and z not in rights else 1.0
        if dt < 0:
            yy = y - 520 * (1 - ease_in(1 + dt / 0.25))
            _chip(c, x, yy, 92, colr)
        else:
            _chip(c, x, y - 24 * math.exp(-dt * 9) * abs(math.sin(dt * 18)), 92, colr, a)
            if dt < 0.8:
                fx.sparks(c, x, y, dt, ["#FFC83D", "#FFFFFF", cols[z % len(cols)]], 12, idx * 7 + 3, 190, 15)
    if picked:
        for j in rights:
            k = ease_out_back(clamp01(g.since(pick) / 0.3))
            K.icon(c, "check", xs[j] + zw / 2 + 4, -zh / 2 - 14, 96 * k, K.GREEN, clamp01(k), 0.5)
    # 封盘章
    cb = d.get("close")
    if cb is not None and g.since(cb) >= 0 and not picked:
        dt = g.since(cb)
        k = clamp01(dt / 0.1)
        txt = d.get("close_text", "封盘！")
        w = K.text_w(txt, 96, "black") + 110
        with K.at(c, 0, -zh * 0.05, -8, 1.7 - 0.7 * ease_in(clamp01(dt / 0.14))):
            K.rr(c, 0, 0, w, 150, 34, "#1A0610", 0.85 * k)
            _neon_rr(c, w, 150, 34, "#FF4D6D", k, 8)
            _neon_text(c, txt, 0, 0, 96, "#FF4D6D", k)
    # 下注时间招牌
    tb = d.get("sign_at", d.get("b0", 0))
    if d.get("sign", True) and g.since(tb) >= 0:
        k = _flick(g.since(tb))
        txt = d.get("sign_text", "下注时间")
        w = K.text_w(txt, 40, "black") + 70
        with K.at(c, 0, -H_ / 2 - 6):
            K.rr(c, 0, 0, w, 74, 37, "#12051F", 0.9 * k)
            _neon_rr(c, w, 74, 37, "#FF3FA8", k, 5)
            _neon_text(c, txt, 0, 0, 40, "#FF3FA8", k)
