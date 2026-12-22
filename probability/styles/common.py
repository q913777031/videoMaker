"""风格样片共用：同一份 10 秒分镜（实测拍点）、音效清单、混音截取、skia 逐帧渲染与混流。

四种风格（neon / phone / pixel / 3d）只换画面，节拍、音效、切点完全相同，便于对比。
"""

import math
import subprocess
import sys
import tempfile
from multiprocessing import get_context
from pathlib import Path

import numpy as np
import skia
import soundfile as sf

from adler import core
from engine import audio

W, H, FPS = 1080, 1920, 30
CUT_BEAT = 19                 # 切在第 19 拍（约 10.2 秒），尾部 TAIL 秒淡出
TAIL = 0.5
OUT = core.ROOT / "out" / "probability" / "styles"

# 分镜（全局拍号）：0 标题砸出 · 4 云散出太阳 · 6 盖章“报错了？” · 8 你押哪个 · 10/11 两个选项 · 12–14 下注 · 16 开奖悬念
HITS = [(0, "kick", 0.8, "开场：降水概率"), (1, "pop", 0.9, "弹出：降水概率"), (2, "ding", 0.9, "弹出：70%"),
        (4, "wood_high", 0.9, "云散，出太阳"), (6, "rim", 1.0, "盖章：报错了？"), (8, "tom", 0.9, "你押哪个？"),
        (10, "pop", 0.9, "选项：预报错了"), (11, "pop", 0.9, "选项：预报没错"), (12, "wood_high", 0.9, "下注"),
        (13, "wood_high", 0.9, "下注"), (14, "wood_high", 0.9, "下注"), (16, "kick", 0.8, "开奖悬念"),
        (18, "ding", 0.7, "闪光")]
CAPTIONS = [(8, 16, "你押哪个？"), (16, 99, "看到最后|揭晓答案")]
CHIPS = [(12, 0), (13, 1), (14, 0)]     # (拍, 押在第几个选项)


def bt(b: float) -> float:
    return core.bt(b)


def since(T: float, b: float) -> float:
    return T - bt(b)


def dur() -> float:
    return core.BEATS[CUT_BEAT]["t"] + TAIL


def caption(T: float) -> str:
    for b0, b1, s in CAPTIONS:
        if bt(b0) <= T < bt(b1):
            return s
    return ""


def pulse(T: float, decay: float = 7.0) -> float:
    """最近一个实测拍点后的衰减脉冲（0–1），强拍更强。"""
    i = int(np.searchsorted(core._BEAT_T, T, side="right")) - 1
    if i < 0:
        return 0.0
    b = core.BEATS[i]
    return math.exp(-(T - b["t"]) * decay) * min(1.0, 0.35 + core.accent(b))


class _Ep:
    events: list


def mix() -> np.ndarray:
    """引擎混音（-14 LUFS、压限、闪避）后截到切点，尾部淡出。"""
    ep = _Ep()
    ep.events = sorted((dict(shot=1, beat=b, t=core.BEATS[b]["t"], sfx=s, gain=g, note=n, b=core.BEATS[b])
                        for b, s, g, n in HITS), key=lambda e: e["t"])
    m, _, _, events = core.build_audio(ep)
    worst = max(abs(e["frame_err"]) for e in events)
    print(f"  {len(events)} 个音效，最大音画偏差 {worst:.2f} 帧")
    n = int(dur() * audio.SR)
    m = m[:n].copy()
    f = int(TAIL * audio.SR)
    m[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    return m


def mux(video: Path, out: Path):
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "mix.wav"
        sf.write(wav, mix(), audio.SR)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-i", str(wav), "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)


_DRAW = None


def _frame(i: int) -> bytes:
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    _DRAW(surf.getCanvas(), i / FPS)
    return surf.makeImageSnapshot().tobytes()


def still(draw, T: float, path: Path):
    surf = skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    draw(surf.getCanvas(), T)
    path.parent.mkdir(parents=True, exist_ok=True)
    surf.makeImageSnapshot().save(str(path), skia.kPNG)


def render(draw, name: str, workers: int = 4) -> Path:
    """逐帧渲染 draw(c, T) 并混入配乐与音效，输出 out/probability/styles/样片_<name>.mp4。"""
    global _DRAW
    _DRAW = draw
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"样片_{name}.mp4"
    n = int(round(dur() * FPS))
    with tempfile.TemporaryDirectory() as tmp:
        silent = Path(tmp) / "v.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
               "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", str(silent)]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        with get_context("fork").Pool(workers) as pool:
            for buf in pool.imap(_frame, range(n), chunksize=6):
                proc.stdin.write(buf)
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("ffmpeg failed")
        mux(silent, out)
    print(out)
    return out


def main(draw, name: str):
    """命令行：无参数渲染样片；--still 秒,秒 导出静帧到 out/probability/styles/stills/。"""
    args = sys.argv[1:]
    if "--still" in args:
        for s in args[args.index("--still") + 1].split(","):
            p = OUT / "stills" / f"{name}_{float(s):05.2f}.png"
            still(draw, float(s), p)
            print(p)
        return
    render(draw, name)
