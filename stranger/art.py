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
