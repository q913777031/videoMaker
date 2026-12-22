"""风格 A · 霓虹赌桌：深色夜场 + 霓虹灯管文字与图形 + 绿色赌桌下注 + 老虎机开奖。

用法：python3 -m probability.styles.neon [--still 1.5,3.6]
"""

import math

import skia

from adler import fx
from adler import kit as K
from engine import gfx
from engine.gfx import clamp01, ease_in, ease_out, ease_out_back, lerp

from . import common as C
from .common import H, W, bt, since

CYAN, PINK, GOLD, RED, GREEN = "#38F3FF", "#FF3FA8", "#FFC93C", "#FF4D4D", "#4DFF9A"
BG0, BG1 = "#070818", "#190B2E"


def _p(color, a=1.0, stroke=0.0, blur=0.0):
    return K.paint(color, a, stroke, blur)


def flick(dt: float) -> float:
    """灯管点亮：前 0.35 秒按固定节奏闪两下再常亮；dt<0 为灭。"""
    if dt < 0:
        return 0.0
    if dt > 0.35:
        return 1.0
    return (0.9, 0.15, 1.0, 0.3, 1.0, 1.0, 1.0)[int(dt / 0.05)]


def ntext(c, s, x, y, size, color, a=1.0, align="center", font="black"):
    """霓虹字：外层大光晕 + 中层光晕 + 发白的灯芯。"""
    if a <= 0:
        return 0
    gfx.draw_text(c, s, x, y, size, font, color, 0.55 * a, align, glow=(color, size * 0.45))
    gfx.draw_text(c, s, x, y, size, font, color, a, align, glow=(color, size * 0.14))
    return gfx.draw_text(c, s, x, y, size, font, K.mix(color, "#FFFFFF", 0.55), a, align)


def npath(c, path, color, a=1.0, width=10.0):
    """霓虹灯管线条。"""
    if a <= 0:
        return
    c.drawPath(path, _p(color, 0.5 * a, width * 3.2, width * 2.2))
    c.drawPath(path, _p(color, a, width, width * 0.4))
    c.drawPath(path, _p(K.mix(color, "#FFFFFF", 0.6), a, width * 0.4))


def nrect(c, x, y, w, h, r, color, a=1.0, width=10.0):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), r, r))
    npath(c, p, color, a, width)


def background(c, T):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)],
                                                                   [K.col(BG0), K.col(BG1), K.col("#05050F")], [0, 0.6, 1])))
    # 远处城市灯点（固定伪随机）
    for i in range(70):
        x = (i * 137.5) % W
        y = 120 + (i * 61.3) % 520
        tw = 0.25 + 0.25 * math.sin(T * (1.3 + i % 5 * 0.4) + i)
        K.dot(c, x, y, 2 + i % 3, (CYAN, PINK, GOLD)[i % 3], 0.15 + tw * 0.4)
    # 透视网格地板
    hy = 1180
    for i in range(-12, 13):
        p = skia.Path()
        p.moveTo(W / 2 + i * 30, hy)
        p.lineTo(W / 2 + i * 260, H)
        c.drawPath(p, _p(PINK, 0.18, 3))
    for j in range(9):
        k = ((j + (T * 1.2) % 1) / 9) ** 2
        y = hy + (H - hy) * k
        c.drawLine(0, y, W, y, _p(PINK, 0.08 + 0.2 * k, 3))


def header(c, T):
    a = clamp01(T / 0.4)
    ntext(c, "了不起的概率思维 · 01", 70, 205, 36, CYAN, 0.8 * a, "left", "sans_medium")
    nrect(c, 920, 205, 170, 64, 32, PINK, 0.8 * a, 4)
    ntext(c, "下注时间", 920, 205, 30, PINK, 0.9 * a, "center", "bold")


def cloud(c, x, y, s, a):
    p = skia.Path()
    for dx, dy, r in ((-0.3, 0.05, 0.25), (0.0, -0.1, 0.33), (0.3, 0.05, 0.24)):
        p.addCircle(x + dx * s, y + dy * s, r * s)
    p2 = skia.Path()
    p2.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 0.55 * s, y, 1.1 * s, 0.3 * s), 0.15 * s, 0.15 * s))
    npath(c, skia.Op(p, p2, skia.PathOp.kUnion_PathOp) or p, CYAN, a, 9)


def rain(c, T, x, y, s, a):
    for i in range(7):
        ph = (T * 1.7 + i * 0.37) % 1.0
        rx = x - 0.45 * s + i * 0.15 * s - ph * 0.08 * s
        ry = y + 0.4 * s + ph * 0.55 * s
        p = skia.Path()
        p.moveTo(rx, ry)
        p.lineTo(rx - 0.04 * s, ry + 0.12 * s)
        npath(c, p, CYAN, a * (1 - ph), 6)


def sun(c, T, x, y, s, a):
    p = skia.Path()
    p.addCircle(x, y, 0.28 * s)
    npath(c, p, GOLD, a, 10)
    for i in range(10):
        ang = i * math.pi / 5 + T * 0.8
        q = skia.Path()
        q.moveTo(x + math.cos(ang) * 0.4 * s, y + math.sin(ang) * 0.4 * s)
        q.lineTo(x + math.cos(ang) * 0.55 * s, y + math.sin(ang) * 0.55 * s)
        npath(c, q, GOLD, a, 8)


def sign(c, T):
    """霓虹招牌：降水概率 70% + 云雨 → 太阳；第 6 拍盖红章。"""
    a = flick(since(T, 0))
    nrect(c, 0, 0, 880, 760, 60, PINK, a, 8)
    ntext(c, "明天", -300, -280, 56, PINK, flick(since(T, 0)), "left")
    ntext(c, "降水概率", -170, -280, 56, PINK, flick(since(T, 1)), "left")
    k = flick(since(T, 2))
    sc = 1 + 0.4 * (1 - ease_out(clamp01(since(T, 2) / 0.25))) if since(T, 2) >= 0 else 1
    with K.at(c, 160, 160, 0, sc):
        ntext(c, "70%", 0, 0, 230, CYAN, k)
    kf = clamp01(since(T, 4) / 0.3)
    if kf < 1:
        cloud(c, -230, 40, 260, a * (1 - kf) * (0.6 if 0 < kf else 1))
        rain(c, T, -230, 40, 260, a * (1 - kf))
    if kf > 0:
        sun(c, T, -230, 60, 300, flick(since(T, 4)))
        ntext(c, "结果：没下雨", 0, 330, 54, GREEN, flick(since(T, 4.3)))
    ds = since(T, 6)
    if ds >= 0:
        ks = clamp01(ds / 0.14)
        with K.at(c, 120, -60, -12, 1.8 - 0.8 * ease_in(ks)):
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-230, -80, 460, 160), 24, 24), _p("#1A0710", 0.85 * ks))
            nrect(c, 0, 0, 460, 160, 24, RED, ks, 10)
            ntext(c, "报错了？", 0, 0, 96, RED, ks)


def chip(c, x, y, s, color, a=1.0):
    K.dot(c, x, y + s * 0.08, s * 0.5, "#000000", 0.4 * a)
    K.dot(c, x, y, s * 0.5, color, a)
    for i in range(8):
        ang = i * math.pi / 4
        K.dot(c, x + math.cos(ang) * s * 0.4, y + math.sin(ang) * s * 0.4, s * 0.07, "#FFFFFF", 0.9 * a)
    K.ring(c, x, y, s * 0.3, "#FFFFFF", s * 0.05, 0.8 * a)
    fx.glow(c, x, y, s * 0.9, color, 0.25 * a)


ZONES = [(-215, "预报错了", PINK), (215, "预报没错", CYAN)]


def table(c, T):
    """赌桌：绿色毡面 + 两个下注区；第 12–14 拍筹码从上方落下（落定帧 = 拍点）。"""
    a = clamp01(since(T, 8) / 0.4)
    if a <= 0:
        return
    c.drawOval(skia.Rect.MakeXYWH(-520, -200, 1040, 420), _p("#0B3B2C", 0.95 * a))
    c.drawOval(skia.Rect.MakeXYWH(-520, -200, 1040, 420), _p(GOLD, 0.7 * a, 6))
    for i, (x, label, col) in enumerate(ZONES):
        k = flick(since(T, 10 + i))
        st = since(T, 10 + i)
        sc = ease_out_back(clamp01(st / 0.3)) if st >= 0 else 0
        if sc <= 0:
            continue
        with K.at(c, x, 0, 0, sc):
            nrect(c, 0, 0, 380, 230, 30, col, k, 8)
            ntext(c, label, 0, -50, 56, col, k)
    stacks = [0, 0]
    for b, zone in C.CHIPS:
        dt = since(T, b)
        if dt < -0.25:
            continue
        x = ZONES[zone][0] + (-40 if stacks[zone] % 2 else 30)
        y = 60 - stacks[zone] * 16
        stacks[zone] += 1
        if dt < 0:
            k = 1 + dt / 0.25
            yy = y - 700 * (1 - ease_in(k))
            chip(c, x, yy, 110, (RED, "#3D7BFF", GOLD)[b % 3])
        else:
            bounce = 26 * math.exp(-dt * 9) * abs(math.sin(dt * 18))
            chip(c, x, y - bounce, 110, (RED, "#3D7BFF", GOLD)[b % 3])
            if dt < 0.9:
                fx.sparks(c, x, y, dt, [GOLD, "#FFFFFF", ZONES[zone][2]], n=14, reach=200, size=16)


def slot(c, T):
    """老虎机：三个转轮持续滚动（问号 / 错 / 对），上方“看到最后 · 开奖”。"""
    dt = since(T, 16)
    if dt < 0:
        return
    sc = ease_out_back(clamp01(dt / 0.35))
    with K.at(c, 0, 0, 0, sc):
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-400, -170, 800, 340), 40, 40), _p("#12051F", 0.95))
        nrect(c, 0, 0, 800, 340, 40, GOLD, 1, 9)
        syms = ["?", "错", "对", "?", "对", "错"]
        for j in range(3):
            x = -250 + j * 250
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x - 100, -130, 200, 260))
            c.drawRect(skia.Rect.MakeXYWH(x - 100, -130, 200, 260), _p("#FFF6E0", 0.95))
            off = (T * (9 + j * 2.5)) % 1
            base = int(T * (9 + j * 2.5))
            for k in range(-1, 2):
                s = syms[(base + k + j * 2) % len(syms)]
                yy = (k + off) * 200
                gfx.draw_text(c, s, x, yy, 140, "black", (RED, "#2050C0", "#1A1A1A")[(base + k) % 3], 0.9)
            c.drawRect(skia.Rect.MakeXYWH(x - 100, -130, 200, 260), skia.Paint(Shader=skia.GradientShader.MakeLinear(
                [(0, -130), (0, 130)], [K.col("#000000", 0.55), K.col("#000000", 0), K.col("#000000", 0.55)], [0, 0.5, 1])))
            c.restore()
            nrect(c, x, 0, 200, 260, 16, PINK, 0.9, 5)
    # 灯泡跑马灯
    for i in range(22):
        ang = i / 22 * math.tau
        on = (i + int(T * 10)) % 3 == 0
        K.dot(c, math.cos(ang) * 470 * sc, math.sin(ang) * 230 * sc, 10, GOLD if on else "#5A4410", 1)
        if on:
            fx.glow(c, math.cos(ang) * 470 * sc, math.sin(ang) * 230 * sc, 40, GOLD, 0.5)


def caption(c, T):
    s = C.caption(T)
    if not s:
        return
    lines = s.split("|")
    for i, ln in enumerate(lines):
        y = 1450 + (i - (len(lines) - 1) / 2) * 96
        ntext(c, ln, W / 2, y, 72, "#FFFFFF", 1)


def draw(c, T):
    shake = 0.0
    for b, amp in ((6, 22), (0, 10), (16, 12)):
        dt = since(T, b)
        if 0 <= dt < 0.3:
            shake = amp * (1 - dt / 0.3)
    sx, sy = math.sin(T * 91) * shake, math.cos(T * 77) * shake
    zoom = 1 + 0.018 * C.pulse(T)
    c.save()
    c.translate(W / 2 + sx, H / 2 + sy)
    c.scale(zoom, zoom)
    c.translate(-W / 2, -H / 2)
    background(c, T)
    header(c, T)
    m = ease_out(clamp01(since(T, 8) / 0.45))
    out = 1 - clamp01(since(T, 16) / 0.3)
    if out > 0:
        with K.at(c, W / 2, lerp(820, 560, m), 0, lerp(1.0, 0.48, m) * (0.7 + 0.3 * out)):
            with K.fade(c, out):
                sign(c, T)
    if since(T, 8) >= 0 and since(T, 16) < 0:
        k = clamp01(since(T, 8) / 0.2)
        with K.at(c, W / 2, 870, 0, 1 + 0.4 * (1 - ease_out(k))):
            ntext(c, "你押哪个？", 0, 0, 120, GOLD, flick(since(T, 8)))
    with K.at(c, W / 2, 1120):
        table(c, T)
    with K.at(c, W / 2, 640):
        slot(c, T)
    c.restore()
    caption(c, T)
    for b, pk in ((0, 0.6), (6, 0.5), (16, 0.45)):
        a = fx.flash_alpha(since(T, b), pk)
        if a > 0:
            c.drawPaint(_p("#FFFFFF", a))


if __name__ == "__main__":
    C.main(draw, "A_霓虹赌桌")
