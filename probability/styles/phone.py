"""风格 C · 手机界面一镜到底：整片就是手机屏幕——天气 App → 红笔标注 → 群聊投票下注 → 群公告留悬念。

用法：python3 -m probability.styles.phone [--still 1.5,3.6]
"""

import math

import skia

from adler import fx
from adler import kit as K
from engine import gfx
from engine.gfx import clamp01, ease_in, ease_in_out, ease_out, ease_out_back, lerp

from . import common as C
from .common import H, W, bt, since

BLUE, GREEN, RED = "#1677FF", "#07C160", "#FA3E3E"


def grad(c, x, y, w, h, top, bot, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), skia.Paint(Shader=skia.GradientShader.MakeLinear(
        [(0, y), (0, y + h)], [K.col(top, a), K.col(bot, a)])))


def txt(c, s, x, y, size, color="#FFFFFF", a=1.0, align="center", font="bold"):
    return gfx.draw_text(c, s, x, y, size, font, color, a, align)


def status_bar(c, dark=False):
    col = "#111111" if dark else "#FFFFFF"
    txt(c, "07:42", 70, 62, 38, col, 1, "left", "bold")
    for i in range(4):
        K.rr(c, 880 + i * 16, 70 - i * 6, 10, 12 + i * 12, 3, col)
    K.rr_stroke(c, 990, 62, 62, 32, 8, col, 3)
    K.rr(c, 984, 62, 44, 22, 4, col)


def pop(dt, dur=0.28):
    return ease_out_back(clamp01(dt / dur)) if dt >= 0 else 0.0


# ---------------------------------------------------------------- 屏 1：天气 App

def weather(c, T):
    k = ease_in_out(clamp01(since(T, 4) / 0.5))
    top = K.mix("#4B5E7A", "#2E8BEA", k)
    bot = K.mix("#8D9DB3", "#FFC46B", k)
    grad(c, 0, 0, W, H, top, bot)
    if k < 1:      # 满屏雨丝
        for i in range(60):
            ph = (T * 1.3 + i * 0.137) % 1
            x = (i * 97.3) % W - ph * 60
            y = ph * H
            c.drawLine(x, y, x - 14, y + 46, K.paint("#FFFFFF", 0.35 * (1 - k), 3))
    else:
        fx.glow(c, 880, 300, 420, "#FFE7A3", 0.45 + 0.1 * C.pulse(T))
    status_bar(c)
    txt(c, "上海市", W / 2, 200, 56, "#FFFFFF", pop(since(T, 0)) and 1, "center", "bold")
    a1 = clamp01(since(T, 1) / 0.2)
    txt(c, "明天 · 降水概率", W / 2, 290, 46, "#FFFFFF", 0.9 * a1, "center", "sans_medium")
    s2 = pop(since(T, 2))
    if s2 > 0:
        with K.at(c, W / 2, 500, 0, s2):
            gfx.draw_text(c, "70%", 0, 0, 280, "black", "#FFFFFF", 1, "center", shadow=(0, 10, 24, "#00000040"))
    # 天气图标
    with K.at(c, W / 2, 830):
        if k < 1:
            K.icon(c, "cloud", 0, 0, 300, "#E8EEF6", 1 - k, 0.6)
            for i in range(5):
                ph = (T * 1.8 + i * 0.3) % 1
                K.seg(c, -110 + i * 55, 110 + ph * 90, -122 + i * 55, 140 + ph * 90, "#CFE3FF", 8, (1 - k) * (1 - ph))
        if k > 0:
            K.icon(c, "sun", 0, 0, 280 * (0.6 + 0.4 * ease_out(k)), "#FFD25E", k, 0.6, T * 20)
    # 逐小时卡片
    a = clamp01(T / 0.5)
    K.rr(c, W / 2, 1180, 940, 300, 40, "#FFFFFF", 0.18 * a)
    for i, (hh, p) in enumerate((("08时", 70), ("10时", 70), ("12时", 60), ("14时", 70), ("16时", 50), ("18时", 40))):
        x = 140 + i * 160
        txt(c, hh, x, 1080, 34, "#FFFFFF", 0.85 * a, "center", "sans_medium")
        if k < 0.5:
            K.icon(c, "cloud", x, 1170, 80, "#FFFFFF", a * (1 - 2 * k), 0.4)
        else:
            K.icon(c, "sun", x, 1170, 70, "#FFE08A", a * (2 * k - 1), 0.4)
        txt(c, f"{p}%", x, 1260, 38, "#D6E9FF", a, "center", "bold")
    # 第 4 拍：通知横幅从顶部落下
    dn = since(T, 4)
    if dn >= -0.25:
        y = lerp(-120, 150, ease_out(clamp01((dn + 0.25) / 0.25)))
        with K.at(c, W / 2, y):
            K.card(c, 0, 0, 980, 150, "#FFFFFF", 0.96, r=36)
            K.rr(c, -400, 0, 84, 84, 20, "#2E8BEA")
            K.icon(c, "sun", -400, 0, 60, "#FFD25E", 1, 0.3)
            txt(c, "天气实况", -330, -28, 34, "#111111", 1, "left", "bold")
            txt(c, "全天晴，无降水", -330, 26, 40, "#333333", 1, "left", "sans_medium")
    # 第 6 拍：红笔圈出 70% + 手写“报错了？”
    dm = since(T, 6)
    if dm >= 0:
        p = clamp01(dm / 0.22)
        path = skia.Path()
        path.addOval(skia.Rect.MakeXYWH(W / 2 - 290, 360, 580, 290))
        meas = skia.PathMeasure(path, False)
        seg = skia.Path()
        meas.getSegment(0, meas.getLength() * p * 1.08, seg, True)
        c.drawPath(seg, K.paint(RED, 0.95, 14))
        ks = clamp01((dm - 0.08) / 0.14)
        with K.at(c, 760, 700, -10, 1.5 - 0.5 * ease_out(ks)):
            gfx.draw_text(c, "报错了？", 0, 0, 100, "black", RED, ks, "center", stroke=("#FFFFFF", 14))


# ---------------------------------------------------------------- 屏 2：群聊投票

def avatar(c, x, y, r, color, ch):
    K.rr(c, x, y, 2 * r, 2 * r, r * 0.3, color)
    txt(c, ch, x, y, r * 1.0, "#FFFFFF", 1, "center", "bold")


VOTES = {11: (0, 0), 12: (128, 40), 13: (212, 96), 14: (301, 117)}


def votes(T):
    v = (0, 0)
    for b in sorted(VOTES):
        if since(T, b) >= 0:
            v = VOTES[b]
    return v


def chat(c, T):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), K.paint("#EDEDED"))
    K.rr(c, W / 2, 110, W, 220, 0, "#F7F7F7")
    status_bar(c, dark=True)
    txt(c, "打工人摸鱼群（386）", W / 2, 165, 44, "#111111", 1, "center", "bold")
    txt(c, "‹", 60, 160, 70, "#111111", 1, "left", "sans")
    c.drawLine(0, 220, W, 220, K.paint("#D8D8D8", 1, 2))
    # 消息 1：老王转发截图
    s = pop(since(T, 8))
    if s > 0:
        with K.at(c, 0, 0, 0, 1):
            avatar(c, 90, 320, 46, "#F0A04B", "王")
            txt(c, "老王", 160, 284, 30, "#888888", 1, "left", "sans_medium")
            with K.at(c, 160 + 330, 380, 0, s):
                K.rr(c, 0, 0, 660, 140, 18, "#FFFFFF")
                txt(c, "说好70%下雨，结果大晴天", 0, -22, 40, "#111111", 1, "center", "sans_medium")
                txt(c, "天气预报是不是瞎报？", 0, 34, 40, "#111111", 1, "center", "sans_medium")
    # 投票卡
    s = pop(since(T, 9))
    if s > 0:
        with K.at(c, 160 + 380, 770, 0, s):
            K.rr(c, 0, 0, 760, 560, 24, "#FFFFFF")
            K.rr(c, 0, -230, 760, 100, 24, GREEN)
            K.rr(c, 0, -195, 760, 30, 0, GREEN)
            txt(c, "投票 · 你押哪个？", 0, -228, 42, "#FFFFFF", 1, "center", "bold")
            n0, n1 = votes(T)
            tot = max(1, n0 + n1)
            for i, (label, n, col) in enumerate((("预报错了", n0, RED), ("预报没错", n1, BLUE))):
                y = -80 + i * 180
                si = pop(since(T, 10 + i))
                if si <= 0:
                    continue
                with K.at(c, 0, y, 0, si):
                    K.rr(c, 0, 0, 680, 130, 20, "#F3F3F3")
                    frac = n / tot if n0 + n1 else 0
                    # 柱子跟随票数缓动
                    prev = [VOTES[b] for b in sorted(VOTES) if since(T, b) >= 0]
                    k = clamp01(min((since(T, b) for b in VOTES if since(T, b) >= 0), default=1) / 0.35)
                    if len(prev) >= 2:
                        p0 = prev[-2][i] / max(1, sum(prev[-2]))
                        frac = lerp(p0, frac, ease_out(k))
                    if frac > 0:
                        K.rr(c, -340 + 340 * frac, 0, 680 * frac, 130, 20, col, 0.22)
                    txt(c, label, -300, 0, 46, "#111111", 1, "left", "bold")
                    if n0 + n1:
                        txt(c, f"{frac * 100:.0f}%", 300, 0, 46, col, 1, "right", "black")
            n = n0 + n1
            txt(c, f"已有 {n} 人下注" if n else "等待下注…", 0, 240, 34, "#888888", 1, "center", "sans_medium")
    # 头像飞入投票（第 12–14 拍）
    for b, zone in C.CHIPS:
        dt = since(T, b)
        if -0.3 <= dt < 0.5:
            k = clamp01((dt + 0.3) / 0.3)
            x = lerp(980, 220, ease_in(k))
            y = lerp(1300, 690 + zone * 180, ease_in(k))
            if dt < 0:
                avatar(c, x, y, 34, ("#5B8DEF", "#E86A92", "#45B36B")[b % 3], ("李", "陈", "周")[b % 3])
            else:
                fx.sparks(c, 220, 690 + zone * 180, dt, [GREEN, "#FFD25E", BLUE], n=14, reach=180, size=14)
    # 第 16 拍：群公告 + 上锁的答案卡
    dp = since(T, 16)
    if dp >= -0.2:
        y = lerp(-140, 300, ease_out(clamp01((dp + 0.2) / 0.3)))
        with K.at(c, W / 2, y):
            K.card(c, 0, 0, 980, 150, "#FFF7E0", 1, r=24)
            txt(c, "📌", -420, 0, 50, "#E8A33B", 1, "center", "bold") if False else K.icon(c, "flag", -420, 0, 70, "#E8A33B", 1, 0.3)
            txt(c, "群公告", -350, -30, 34, "#B07A10", 1, "left", "bold")
            txt(c, "答案在视频最后公布，先别划走", -350, 26, 40, "#333333", 1, "left", "sans_medium")
        sl = pop(since(T, 17))
        if sl > 0:
            with K.at(c, W / 2, 1270, 0, sl):
                K.rr(c, 0, 0, 640, 200, 28, "#2B2B2B")
                fx.glow(c, 0, 0, 380, "#FFD25E", 0.25 + 0.2 * C.pulse(T))
                K.rr(c, -200, 10, 80, 64, 10, "#FFD25E")
                arc = skia.Path()
                arc.addArc(skia.Rect.MakeXYWH(-230, -60, 60, 80), 180, 180)
                c.drawPath(arc, K.paint("#FFD25E", 1, 12))
                txt(c, "正确答案", 60, -30, 44, "#FFFFFF", 1, "center", "bold")
                txt(c, "▒▒▒▒▒", 60, 34, 44, "#777777", 1, "center", "bold")
    # 输入栏
    K.rr(c, W / 2, H - 90, W, 180, 0, "#F7F7F7")
    K.rr(c, W / 2 - 40, H - 100, 760, 90, 16, "#FFFFFF")


def caption(c, T):
    s = C.caption(T)
    if not s:
        return
    lines = s.split("|")
    w = max(gfx.text_width(ln, 64, "black") for ln in lines) + 90
    h = 90 * len(lines) + 40
    K.rr(c, W / 2, 1560, w, h, 30, "#000000", 0.72)
    for i, ln in enumerate(lines):
        gfx.draw_text(c, ln, W / 2, 1560 + (i - (len(lines) - 1) / 2) * 90, 64, "black", "#FFFFFF", 1, "center")


def draw(c, T):
    sw = ease_in_out(clamp01(since(T, 8) / 0.35)) if since(T, 8) >= -0.0 else 0.0
    shake = 16 * (1 - clamp01(since(T, 6) / 0.25)) if 0 <= since(T, 6) < 0.25 else 0
    c.save()
    c.translate(math.sin(T * 90) * shake, 0)
    if sw < 1:
        with K.at(c, -W * sw):
            weather(c, T)
    if sw > 0:
        with K.at(c, W * (1 - sw)):
            chat(c, T)
    c.restore()
    caption(c, T)
    for b, pk in ((0, 0.5), (6, 0.35), (16, 0.35)):
        a = fx.flash_alpha(since(T, b), pk)
        if a > 0:
            c.drawPaint(K.paint("#FFFFFF", a))


if __name__ == "__main__":
    C.main(draw, "C_手机界面")
