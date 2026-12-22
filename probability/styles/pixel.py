"""风格 D · 夜色像素风（竖屏）：180×320 像素场景放大 6 倍，RPG 对话框打字、选项菜单下注、宝箱悬念。

用法：python3 -m probability.styles.pixel [--still 1.5,3.6]
"""

import math

import skia

from adler import kit as K
from engine import gfx
from engine.gfx import clamp01, ease_in, ease_out, lerp

from . import common as C
from .common import H, W, bt, since

S = 6                      # 像素放大倍数
LW, LH = W // S, H // S    # 180×320
GOLD, RED, CYAN, WHITE, INK = "#FFD45E", "#FF5A5A", "#7FE3FF", "#F4F1E8", "#0E1020"
NEAREST = skia.SamplingOptions(skia.FilterMode.kNearest)


def px(c, x, y, w, h, color, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(int(x), int(y), int(w), int(h)), K.paint(color, a))


def sprite(c, rows, x, y, s, pal, a=1.0):
    """按字符画绘制像素精灵：rows 每个字符一格，'.' 透明，pal 字符→颜色；s 为每格边长。"""
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ".":
                c.drawRect(skia.Rect.MakeXYWH(x + i * s, y + j * s, s, s), K.paint(pal[ch], a))


HERO = ["..hhhh..", ".hhhhhh.", ".hffffh.", ".feffef.", ".ffffff.", "..ffff..", ".bbbbbb.", "bbbbbbbb",
        "fbbbbbbf", ".bbbbbb.", ".bb..bb.", ".bb..bb.", ".kk..kk."]
HERO_PAL = {"h": "#2A1E1A", "f": "#F2C9A0", "e": "#1A1A1A", "b": "#3E7CB1", "k": "#20242E"}
COIN = ["..yyyy..", ".yYYYYy.", "yYYyyYYy", "yYyYYyYy", "yYyYYyYy", "yYYyyYYy", ".yYYYYy.", "..yyyy.."]
COIN_PAL = {"y": "#C98A1A", "Y": "#FFD45E"}
CHEST = ["..oooooooooo..", ".oWWWWWWWWWWo.", "oWwwwwwwwwwwWo", "oWwwwwggwwwwWo", "oooooogGgooooo",
         "oWwwwwgGgwwwWo", "oWwwwwwwwwwwWo", "oWwwwwwwwwwwWo", "oooooooooooooo"]
CHEST_PAL = {"o": "#2A1608", "W": "#8A5A2B", "w": "#B57B3E", "g": "#FFD45E", "G": "#FFF3B0"}


def scene(c, T):
    """低分辨率层：夜雨城市 → 第 4 拍雨停、天边泛起朝霞、太阳升起。"""
    k = clamp01(since(T, 4) / 0.6)
    night = ["#141A33", "#1B2342", "#222D52", "#2A3861", "#33446E", "#3C507A"]
    dawn = ["#2B3D78", "#4E5A9C", "#9C6E9E", "#E0897A", "#F7B37A", "#FFD99A"]
    for i in range(6):
        px(c, 0, i * 30, LW, 30, K.mix(night[i], dawn[i], k))
    # 太阳
    if k > 0:
        sy = lerp(178, 140, ease_out(k))
        for r, col in ((16, "#FFE6A0"), (12, "#FFD45E"), (9, "#FFF3B0")):
            for dy in range(-r, r + 1):
                w = int(math.sqrt(max(0, r * r - dy * dy)))
                px(c, 57 - w, sy + dy, 2 * w, 1, col, 0.35 if r == 16 else 1)
    # 远景楼群
    for i, (x, w, h) in enumerate(((0, 26, 70), (24, 20, 95), (42, 30, 60), (70, 22, 110), (90, 34, 80), (122, 24, 100),
                                   (144, 36, 72))):
        top = 215 - h
        px(c, x, top, w, h, K.mix("#0C1022", "#3A2E4E", k))
        for yy in range(top + 6, 210, 8):
            for xx in range(x + 3, x + w - 3, 6):
                if (xx * 7 + yy * 3 + i) % 5 < 2:
                    lit = 0.9 if ((xx + yy + int(T * 2)) % 11) else 0.4
                    px(c, xx, yy, 2, 3, "#FFD87A", lit * (1 - 0.6 * k))
    # 街道
    px(c, 0, 215, LW, 105, K.mix("#151827", "#3B3448", k))
    for i in range(10):
        px(c, i * 20 + 4, 262, 10, 2, "#5A6080", 0.6)
    # 路灯
    px(c, 30, 140, 3, 76, "#2C3146")
    px(c, 26, 138, 12, 4, "#2C3146")
    if k < 1:
        px(c, 28, 142, 8, 3, "#FFE7A0", 1 - k)
        for r in range(1, 6):
            px(c, 32 - r * 4, 145 + r * 12, r * 8, 12, "#FFE7A0", 0.05 * (1 - k))
    # 雨
    if k < 1:
        for i in range(70):
            ph = (T * 1.6 + i * 0.173) % 1
            x = (i * 37) % LW
            y = ph * 300
            px(c, x, y, 1, 4, CYAN, 0.6 * (1 - k))
        for i in range(8):     # 水洼涟漪
            ph = (T * 1.2 + i * 0.31) % 1
            px(c, (i * 53) % 170, 230 + (i * 17) % 60, int(2 + ph * 8), 1, CYAN, 0.5 * (1 - ph) * (1 - k))


def hero(c, T):
    bob = 1 if int(T * 3) % 2 else 0
    x, y = 110, 193 + bob
    sprite(c, HERO, x, y, 3, HERO_PAL)
    # 收起的伞
    px(c, x + 26, y + 12, 3, 30, "#C04848")
    px(c, x + 24, y + 40, 4, 3, "#20242E")
    if 0 <= since(T, 4) < 2.2:            # 抬头冒出“！”
        px(c, x + 9, y - 22, 5, 12, WHITE)
        px(c, x + 9, y - 7, 5, 4, WHITE)


def box(c, x, y, w, h, a=1.0):
    """RPG 对话框：深底 + 白色双像素边框（全分辨率，按 6px 栅格）。"""
    px(c, x, y, w, h, INK, 0.92 * a)
    px(c, x + 6, y + 6, w - 12, 6, WHITE, a)
    px(c, x + 6, y + h - 12, w - 12, 6, WHITE, a)
    px(c, x + 6, y + 6, 6, h - 12, WHITE, a)
    px(c, x + w - 12, y + 6, 6, h - 12, WHITE, a)
    for cx, cy in ((x, y), (x + w - 6, y), (x, y + h - 6), (x + w - 6, y + h - 6)):
        px(c, cx, cy, 6, 6, INK, a)


def typed(s, T, b0, b1):
    """打字机：第 b0 拍到第 b1 拍逐字出现。"""
    k = clamp01(since(T, b0) / max(1e-6, bt(b1) - bt(b0)))
    return s[: int(round(len(s) * k))]


def ptext(c, s, x, y, size, color, a=1.0, align="center"):
    """像素感文字：硬阴影（右下 6px）+ 正文。"""
    gfx.draw_text(c, s, x + 6, y + 6, size, "black", "#000000", 0.85 * a, align)
    return gfx.draw_text(c, s, x, y, size, "black", color, a, align)


def blocky(c, s, x, y, size, color, a=1.0, scale=S):
    """真像素字：在低分辨率画布上画字再最近邻放大（无抗锯齿边缘）。"""
    w = int(gfx.text_width(s, size, "black")) + 8
    h = int(size * 1.5)
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    sc = surf.getCanvas()
    gfx.draw_text(sc, s, w / 2 + 1, h / 2 + 1, size, "black", "#000000", 1, "center")
    gfx.draw_text(sc, s, w / 2, h / 2, size, "black", color, 1, "center")
    img = surf.makeImageSnapshot()
    c.drawImageRect(img, skia.Rect.MakeXYWH(x - w * scale / 2, y - h * scale / 2, w * scale, h * scale), NEAREST,
                    K.paint("#FFFFFF", a))


def dialog(c, T):
    """0–8 拍：天气播报员对话框打字；第 2 拍 70% 砸出；第 4 拍补一句；第 6 拍像素红章。"""
    a = clamp01(T / 0.3) * (1 - clamp01(since(T, 8) / 0.25))
    if a <= 0:
        return
    box(c, 60, 300, 960, 480, a)
    px(c, 96, 270, 300, 66, GOLD, a)
    gfx.draw_text(c, "天气播报员", 246, 303, 38, "black", INK, a, "center")
    ptext(c, typed("明天降水概率：", T, 0, 1.4), 120, 410, 64, WHITE, a, "left")
    if since(T, 2) >= 0:
        sc = 1 + 0.5 * (1 - ease_out(clamp01(since(T, 2) / 0.18)))
        with K.at(c, 540, 560, 0, sc):
            blocky(c, "70%", 0, 0, 30, GOLD, a, 6)
    if since(T, 4) >= 0:
        ptext(c, typed("……结果：全天晴。", T, 4, 5.2), 120, 710, 56, CYAN, a, "left")
    ds = since(T, 6)
    if ds >= 0:
        ks = clamp01(ds / 0.12)
        with K.at(c, 760, 560, -8, 1.6 - 0.6 * ease_in(ks)):
            px(c, -230, -90, 460, 180, RED, ks)
            px(c, -218, -78, 436, 156, INK, ks)
            blocky(c, "报错了？", 0, 0, 16, RED, ks, 6)


def menu(c, T):
    """8–16 拍：选项菜单“你押哪个？”，光标随拍跳动；第 12–14 拍金币落进选项。"""
    a = clamp01(since(T, 8) / 0.2) * (1 - clamp01(since(T, 16) / 0.25))
    if a <= 0:
        return
    sc = 1 + 0.3 * (1 - ease_out(clamp01(since(T, 8) / 0.18)))
    with K.at(c, 540, 470, 0, sc):
        blocky(c, "你押哪个？", 0, 0, 20, GOLD, a, 6)
    box(c, 120, 600, 840, 420, a)
    cur = 0
    for b, z in C.CHIPS:
        if since(T, b) >= 0:
            cur = z
    if since(T, 11) >= 0 and since(T, 12) < 0:
        cur = 1
    for i, label in enumerate(("预报错了", "预报没错")):
        if since(T, 10 + i) < 0:
            continue
        y = 720 + i * 170
        ptext(c, label, 300, y, 72, WHITE, a, "left")
        if i == cur and int(T * 4) % 2 == 0:
            sprite(c, ["x...", "xx..", "xxx.", "xxxx", "xxx.", "xx..", "x..."], 200, y - 42, 12, {"x": GOLD}, a)
    stacks = [0, 0]
    for b, z in C.CHIPS:
        dt = since(T, b)
        if dt < -0.25:
            continue
        x = 760 + stacks[z] * 56
        y = 720 + z * 170 - 48
        stacks[z] += 1
        yy = y - 600 * (1 - ease_in(clamp01((dt + 0.25) / 0.25))) if dt < 0 else y - 30 * math.exp(-dt * 9) * abs(math.sin(dt * 16))
        sprite(c, COIN, x, yy, 12, COIN_PAL, a)
        if 0 <= dt < 0.5:
            for j in range(6):
                ang = j * math.pi / 3
                r = 40 + 200 * dt
                px(c, x + 48 + math.cos(ang) * r, y + 48 + math.sin(ang) * r, 12, 12, GOLD, 1 - dt / 0.5)


def chest(c, T):
    """16 拍起：上锁的宝箱随拍跳动、闪光；上方像素大字“看到最后 · 开宝箱”。"""
    dt = since(T, 16)
    if dt < 0:
        return
    k = ease_out(clamp01(dt / 0.3))
    hop = 18 * C.pulse(T, 9)
    with K.at(c, 540, 480, 0, 0.6 + 0.4 * k):
        blocky(c, "看到最后", 0, 0, 22, GOLD, k, 6)
    x, y = 540 - 14 * 24 / 2, 700 - hop
    sprite(c, CHEST, x, y, 24, CHEST_PAL, k)
    for j in range(8):
        ph = (T * 0.9 + j * 0.125) % 1
        ang = j * math.pi / 4 + T
        r = 220 + ph * 120
        px(c, 540 + math.cos(ang) * r, 810 + math.sin(ang) * r * 0.6, 12, 12, GOLD, k * (1 - ph))
    if since(T, 18) >= 0:
        f = 1 - clamp01(since(T, 18) / 0.4)
        px(c, 0, 0, W, H, WHITE, 0.35 * f)


def caption(c, T):
    s = C.caption(T)
    if not s:
        return
    lines = s.split("|")
    w = max(gfx.text_width(ln, 60, "black") for ln in lines) + 120
    h = 84 * len(lines) + 60
    box(c, int((W - w) / 2 / 6) * 6, 1500 - h // 2, int(w / 6) * 6, int(h / 6) * 6)
    for i, ln in enumerate(lines):
        ptext(c, ln, W / 2, 1500 + (i - (len(lines) - 1) / 2) * 84, 60, WHITE)


def draw(c, T):
    low = skia.Surface.MakeRaster(skia.ImageInfo.Make(LW, LH, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    lc = low.getCanvas()
    scene(lc, T)
    hero(lc, T)
    shake = 0
    for b, amp in ((6, 4), (0, 2), (16, 2)):
        if 0 <= since(T, b) < 0.3:
            shake = amp
    ox = (int(T * 60) % 3 - 1) * shake * S
    c.drawImageRect(low.makeImageSnapshot(), skia.Rect.MakeXYWH(ox, 0, W, H), NEAREST)
    with K.at(c, ox):
        dialog(c, T)
        menu(c, T)
        chest(c, T)
    caption(c, T)
    gfx.draw_text(c, "了不起的概率思维 · 01", 60, 150, 34, "black", WHITE, 0.9, "left")


if __name__ == "__main__":
    C.main(draw, "D_夜色像素")
