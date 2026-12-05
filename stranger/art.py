"""《局外人》专用元件：通勤循环、职场面具、西西弗推石。坐标以元素中心为原点。"""

import math

import skia

from adler import fx
from adler import kit as K
from engine.gfx import clamp01, ease_out, lerp

GROUND_Y = 1130

ROUTINE = ["起床", "地铁", "工位", "午饭", "地铁", "睡觉"]
DAYS = ["周一", "周二", "周三", "周四", "周五", "周六"]


def ground(g):
    K.ground(g.c, GROUND_Y)


def routine(c, g, el_t, d):
    """通勤循环：第 0–5 拍六个节点依次弹出；之后高亮块沿环逐拍转圈；第 6–11 拍中心逐拍换成周一…周六；
    第 12 拍中心砸下红色“为什么？”。"""
    rx, ry = 330, 300
    n = len(ROUTINE)
    pts = [(rx * math.cos(-math.pi / 2 + 2 * math.pi * i / n), ry * math.sin(-math.pi / 2 + 2 * math.pi * i / n))
           for i in range(n)]
    ring_a = g.p(0, 0.5)
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry))
    c.drawPath(p, K.paint(K.LINE, ring_a, stroke=10))
    step = math.floor(max(0.0, g.since(0)) / max(1e-6, g.b(1) - g.b(0)))
    hot = int(step) % n
    for i, (x, y) in enumerate(pts):
        k = clamp01(g.since(i) / 0.3)
        if k <= 0:
            continue
        lit = g.since(6) >= 0 and i == hot
        if lit:
            fx.glow(c, x, y, 120, K.GOLD, 0.35 + 0.2 * g.pulse(6))
        with K.at(c, x, y, 0, 0.3 + 0.7 * ease_out(k)):
            K.card(c, 0, 0, 190, 96, g.acc if lit else K.PAPER, k, r=48)
            K.text(c, ROUTINE[i], 0, 0, 44, "serif_black", K.PAPER if lit else K.INK, k)
    if g.since(12) >= 0:
        dt = g.since(12)
        sc = 1 + 0.5 * (1 - ease_out(clamp01(dt / 0.2)))
        fx.glow(c, 0, 0, 260, K.RED, 0.3 + 0.2 * g.pulse(5))
        with K.at(c, 0, 0, -4, sc):
            K.rr(c, 0, 0, 380, 150, 75, K.RED)
            K.text(c, "为什么？", 0, 0, 80, "serif_black", K.PAPER)
        return
    if g.since(6) >= 0:
        i = min(5, int(max(0.0, g.since(6)) // max(1e-6, g.b(7) - g.b(6))))
        bi = 6 + i
        sc = 1 + 0.3 * (1 - ease_out(clamp01(g.since(bi) / 0.18)))
        with K.at(c, 0, 0, 0, sc):
            K.text(c, DAYS[i], 0, 0, 110, "black", K.INK)
        K.text(c, "同一个节奏", 0, 100, 36, "sans_medium", K.INK2)


def mask(c, x, y, s, color, alpha=1.0, mood="smile"):
    """手持面具：椭圆脸 + 两只眼洞 + 笑弧，下方一根木柄。"""
    K.seg(c, x, y + s * 0.4, x, y + s * 0.95, "#94693C", s * 0.07, alpha)
    p = skia.Path()
    p.addOval(skia.Rect.MakeXYWH(x - s * 0.36, y - s * 0.46, s * 0.72, s * 0.92))
    with K.paper(c, alpha):
        c.drawPath(p, K.paint(color))
    for dx in (-0.13, 0.13):
        K.rr(c, x + dx * s, y - s * 0.1, s * 0.14, s * 0.07, s * 0.035, K.INK, alpha)
    arc = skia.Path()
    arc.addArc(skia.Rect.MakeXYWH(x - s * 0.17, y - s * 0.02, s * 0.34, s * 0.24), 20, 140)
    c.drawPath(arc, K.paint(K.INK, alpha, stroke=s * 0.04))
    for dx in (-0.22, 0.22):
        K.dot(c, x + dx * s, y + s * 0.08, s * 0.06, "#F2A38E", alpha * 0.8)


MASKS = [("开会点头", "#F6E2C0"), ("群里收到", "#DCE8F0"), ("年会鼓掌", "#F3D3CB"), ("朋友圈点赞", "#E2EBD3")]


def masks(c, g, el_t, d):
    """四张面具依次在第 0、2、4、6 拍弹出（带标签）；第 8 拍起随拍左右晃动，像在机械地表演。"""
    for i, (name, col) in enumerate(MASKS):
        k = clamp01(g.since(2 * i) / 0.3)
        if k <= 0:
            continue
        x = -330 + i * 220
        y = -40 + (1 - ease_out(k)) * 160
        rot = 6 * math.sin(g.t * 5 + i) * clamp01(g.since(8) / 0.3)
        with K.at(c, x, y, rot, 0.4 + 0.6 * ease_out(k)):
            mask(c, 0, 0, 200, col, k)
        K.text(c, name, x, 200, 36, "sans_medium", K.INK2, k)


def sisyphus(c, g, el_t, d):
    """西西弗推石：斜坡 + 巨石 + 推石的人；巨石沿坡缓慢上移并滚动，人物跟随迈步。"""
    x0, y0, x1, y1 = -460, 260, 460, -120
    K.poly(c, [(x0, y0), (x1, y1), (x1, y0)], "#D8C3A0")
    K.seg(c, x0, y0, x1, y1, "#B99A6B", 10)
    ang = math.atan2(y1 - y0, x1 - x0)
    u = lerp(0.42, 0.56, g.span(0, 8))
    bx, by = lerp(x0, x1, u), lerp(y0, y1, u)
    r = 120
    nx, ny = math.sin(ang), -math.cos(ang)       # 坡面法线（朝上）
    cx, cy = bx + nx * r, by + ny * r
    fx.glow(c, cx, cy, 220, K.GOLD, 0.22 + 0.15 * g.pulse(5))
    with K.paper(c, 1):
        c.drawCircle(cx, cy, r, K.paint("#8C8478"))
    roll = -(u - 0.42) * 900
    for k in range(3):
        a = math.radians(roll + k * 120)
        K.seg(c, cx + 0.3 * r * math.cos(a), cy + 0.3 * r * math.sin(a),
              cx + 0.75 * r * math.cos(a + 0.4), cy + 0.75 * r * math.sin(a + 0.4), "#6F685E", 8)
    fu = u - 0.17
    fx_, fy_ = lerp(x0, x1, fu), lerp(y0, y1, fu)
    phase = (u - 0.42) * 40
    p = K.blend(K.walk(phase, 0.6, "push"), "push", 0.5)
    K.figure(c, fx_, fy_, 300, p, K.HERO, K.SKIN, 1, 1, d.get("mood", "smile"), "short")


# ---------------------------------------------------------------- 系列通用元件（02–08）

def phone_feed(c, g, el_t, d):
    """手机信息流：卡片持续上滑，速度随 speed 变化；hot 拍起屏幕变红（刷到停不下来）。"""
    w, h = d.get("w", 300), d.get("h", 560)
    K.card(c, 0, 0, w + 30, h + 30, K.DARK, 1, r=40)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h))
    K.rr(c, 0, 0, w, h, 24, "#EEF2F6")
    off = (g.t * d.get("speed", 260)) % 170
    cols = ["#F3D3CB", "#DCE8F0", "#E2EBD3", "#F6E2C0"]
    for i in range(-1, 6):
        y = -h / 2 + 90 + i * 170 - off
        K.rr(c, 0, y, w - 40, 140, 18, cols[(i + int(g.t * d.get("speed", 260) // 170)) % 4])
        K.rr(c, -w / 2 + 70, y - 30, 60, 60, 30, K.PAPER)
        K.rr(c, 30, y - 30, 140, 16, 8, K.PAPER)
        K.rr(c, 10, y + 10, 180, 16, 8, K.PAPER)
    c.restore()
    hot = d.get("hot")
    if hot is not None and g.since(hot) >= 0:
        fx.glow(c, 0, 0, 260, K.RED, 0.25 + 0.2 * g.pulse(5))


def button(c, g, el_t, d):
    """红色按钮：在 presses 列出的拍按下（下沉 + 电光），旁边计数。"""
    pressed = 0
    down = 0.0
    for b in d.get("presses", []):
        dt = g.since(b)
        if dt >= 0:
            pressed += 1
            down = max(down, 1 - clamp01(dt / 0.25))
    K.rr(c, 0, 50, 260, 60, 20, K.DARK)
    K.rr(c, 0, 20 + 20 * down, 180, 70, 35, K.RED)
    K.rr(c, 0, 0 + 20 * down, 180, 40, 20, "#F07A5C")
    if down > 0:
        for k in range(5):
            a = k * 1.25 + g.t * 3
            K.seg(c, 140 * math.cos(a), -40 + 90 * math.sin(a), 200 * math.cos(a + 0.3), -40 + 130 * math.sin(a + 0.3),
                  K.GOLD, 8, down)
    if d.get("label", True):
        K.text(c, f"按了 {pressed} 次", 0, 140, 40, "sans_medium", K.INK2)


def bars(c, g, el_t, d):
    """横向对比条：items [(名称, 比例 0–1, 颜色, 拍)]，每条在对应拍从左长出；note 为条下小字。"""
    items = d.get("items", [])
    w = d.get("w", 640)
    for i, (name, v, col, b) in enumerate(items):
        y = i * 150
        k = ease_out(clamp01(g.since(b) / 0.6))
        if g.since(b) < 0:
            continue
        K.text(c, name, -w / 2 - 30, y, 44, "serif_black", K.INK, 1, "right")
        K.rr(c, 0, y, w, 70, 35, K.LINE)
        bw = max(1.0, w * v * k)
        K.rr(c, -w / 2 + bw / 2, y, bw, 70, 35, col)
        if k >= 1 and d.get("show_pct", False):
            K.text(c, f"{round(v * 100)}%", -w / 2 + bw + 60, y, 40, "black", col)


def asch(c, g, el_t, d):
    """阿希线段：左边标准线，右边 A/B/C 三条；第 b_hi 拍正确答案 C 亮绿；第 b_crowd 拍起众人气泡都喊 A。"""
    K.card(c, -250, 0, 260, 420, K.PAPER, 1, r=24)
    K.seg(c, -250, -120, -250, 120, K.INK, 14)
    K.text(c, "标准线", -250, 170, 36, "sans_medium", K.INK2)
    K.card(c, 190, 0, 480, 420, K.PAPER, 1, r=24)
    for i, (name, L) in enumerate((("A", 170), ("B", 300), ("C", 240))):
        x = 50 + i * 140
        hi = name == "C" and g.since(d.get("b_hi", 99)) >= 0
        K.seg(c, x, 120 - L, x, 120, K.GREEN if hi else K.INK, 14)
        K.text(c, name, x, 170, 40, "black", K.GREEN if hi else K.INK2)
    bc = d.get("b_crowd")
    if bc is not None:
        for j in range(5):
            k = clamp01(g.since(bc + j * 0.5) / 0.25)
            if k <= 0:
                continue
            x = -380 + j * 190
            with K.at(c, x, 330, 0, 0.5 + 0.5 * ease_out(k)):
                K.bubble(c, 0, 0, "A！", 40, alpha=k)


def sea(c, g, el_t, d):
    """海与太阳：两层起伏的海浪，上方一颗随拍呼吸的太阳；swimmer=True 时画两个浮在水面的人头。"""
    sx, sy = d.get("sun", (240, -260))
    fx.glow(c, sx, sy, 220, K.GOLD, 0.35 + 0.2 * g.pulse(5))
    K.dot(c, sx, sy, 90, K.GOLD)
    for layer, (col, amp, y0, sp) in enumerate((("#7FB2C9", 22, 40, 1.4), ("#5E8FA8", 28, 110, 1.9))):
        p = skia.Path()
        p.moveTo(-480, 300)
        for i in range(0, 49):
            x = -480 + i * 20
            p.lineTo(x, y0 + amp * math.sin(x * 0.02 + g.t * sp + layer))
        p.lineTo(480, 300)
        p.close()
        c.drawPath(p, K.paint(col))
    if d.get("swimmer", False):
        for i, x in enumerate((-60, 60)):
            y = 30 + 10 * math.sin(g.t * 2 + i)
            K.dot(c, x, y, 34, K.SKIN)
            K.rr(c, x, y - 22, 64, 24, 12, K.INK if i == 0 else "#6B4A3A")


def stars(c, g, el_t, d):
    """夜空：深色圆角舞台 + 随机星星逐渐亮起并闪烁；moon=True 画一弯月。"""
    w, h = d.get("w", 900), d.get("h", 640)
    K.rr(c, 0, 0, w, h, 40, "#1E2438", clamp01(el_t / 0.5))
    import numpy as np
    rng = np.random.default_rng(7)
    n = d.get("n", 40)
    for i in range(n):
        x, y = rng.uniform(-w / 2 + 30, w / 2 - 30), rng.uniform(-h / 2 + 30, h / 2 - 30)
        k = clamp01((el_t - i * 0.06) / 0.4)
        tw = 0.6 + 0.4 * math.sin(g.t * 3 + i)
        K.star(c, x, y, rng.uniform(5, 12), K.GOLD, k * tw)
    if d.get("moon", True):
        K.dot(c, w / 2 - 140, -h / 2 + 130, 60, "#F5E9C8")
        K.dot(c, w / 2 - 115, -h / 2 + 115, 56, "#1E2438")


def lego(c, g, el_t, d):
    """两张桌子：左“有意义”组拼好的模型逐个留在桌上（拍 keep），右“西西弗”组拼好就被当面拆散（拍 broke）。"""
    for side, (title, col) in enumerate((("拼好留着", K.GREEN), ("当面拆掉", K.RED))):
        cx = -230 + side * 460
        K.rr(c, cx, 160, 400, 24, 10, "#B98A55")
        K.text(c, title, cx, 230, 40, "serif_black", col)
    for i, b in enumerate(d.get("keep", [])):
        k = clamp01(g.since(b) / 0.3)
        if k <= 0:
            continue
        x = -390 + (i % 5) * 80
        y = 110 - (i // 5) * 110 - (1 - ease_out(k)) * 200
        _robot(c, x, y, 70, g.acc, k)
    for b in d.get("broke", []):
        dt = g.since(b)
        if dt < 0:
            continue
        if dt < 0.5:
            _robot(c, 230, 110, 90, K.INK2, 1)
        else:
            k = clamp01((dt - 0.5) / 0.4)
            for j in range(6):
                a = j * 1.05
                K.rr(c, 230 + math.cos(a) * 120 * k, 110 - 60 * k + math.sin(a) * 50 * k + 50 * k * k, 26, 26, 6,
                     K.INK2, 1 - 0.3 * k)


def _robot(c, x, y, s, col, a=1.0):
    """乐高小机器人：头 + 身体 + 两只手。"""
    K.rr(c, x, y - s * 0.45, s * 0.5, s * 0.36, s * 0.08, col, a)
    K.rr(c, x, y, s * 0.7, s * 0.56, s * 0.1, col, a)
    K.dot(c, x - s * 0.1, y - s * 0.47, s * 0.06, K.PAPER, a)
    K.dot(c, x + s * 0.1, y - s * 0.47, s * 0.06, K.PAPER, a)
    K.rr(c, x - s * 0.45, y, s * 0.16, s * 0.4, s * 0.06, K.shade(col), a)
    K.rr(c, x + s * 0.45, y, s * 0.16, s * 0.4, s * 0.06, K.shade(col), a)


def inbox(c, g, el_t, d):
    """收件箱：未读数在 b0→b1 拍间从 0 涨到 n，b_clear 拍清零（绿勾），之后又涨回来。"""
    K.card(c, 0, 0, 560, 360, K.PAPER, 1, r=30)
    K.rr(c, 0, -130, 560, 70, 20, K.DARK)
    K.text(c, "收件箱", 0, -130, 40, "serif_black", K.PAPER)
    n = d.get("n", 99)
    b0, b1, bc = d.get("b0", 0), d.get("b1", 4), d.get("b_clear", 6)
    if g.since(bc) < 0:
        v = round(n * g.span(b0, b1))
    else:
        v = round(n * g.span(bc + 2, bc + 8))
    if g.since(bc) >= 0 and g.since(bc + 2) < 0:
        K.icon(c, "check", 0, 40, 160, K.GREEN, 1, 0.5)
    else:
        K.text(c, f"{v}" if v < 99 else "99+", 0, 40, 130, "black", K.RED if v > 30 else K.INK)
        K.text(c, "封未读", 0, 140, 34, "sans_medium", K.INK2)
