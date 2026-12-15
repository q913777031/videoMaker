"""《了不起的概率思维》系列专用元件：天气 App 卡片、雨伞。坐标以元素中心为原点。"""

import math

import skia

from adler import fx
from adler import kit as K
from engine.gfx import clamp01, ease_in, ease_out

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
