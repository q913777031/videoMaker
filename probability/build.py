"""《了不起的概率思维》：复用阿德勒系列引擎（adler.core / adler.build）与光效层（adler.fx）。

用法与 adler.build 相同，另加样片模式：
    python3 -m probability.build 01 --sheet        # 逐镜联系表
    python3 -m probability.build 01 --sample 10    # 只渲染开头约 10 秒样片（切在最接近的实测拍点，尾部 0.5 秒淡出）
"""

import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

from adler import build as B
from adler import core
from engine import audio

core.SERIES.update(name="了不起的概率思维", count="8讲", prefix="概率思维", tagline="在不确定里做好判断")
B.PKG = "probability"
B.OUT = B.ROOT / "out" / "probability"
B.MODS = {"01": "ep01_uncertain", "02": "ep02_bayes", "03": "ep03_risk", "04": "ep04_large",
          "05": "ep05_cause", "06": "ep06_regress", "07": "ep07_markov", "08": "ep08_llm"}

TAIL = 0.5


def sample(key: str, seconds: float) -> Path:
    """渲染开头样片：在最接近 seconds 的实测拍点切断，混音尾部 TAIL 秒淡出；画面照常延续到淡出结束。"""
    ep = B.load(key)
    beat = min(range(core.N_BEATS), key=lambda i: abs(core.BEATS[i]["t"] - seconds))
    cut = core.BEATS[beat]["t"]
    dur = cut + TAIL
    mix, _, _, events = core.build_audio(ep)
    n = int(dur * audio.SR)
    mix = mix[:n].copy()
    fade = int(TAIL * audio.SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None] ** 1.5
    out_dir = B.OUT / f"ep{key}"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"样片_{ep.concept}_{dur:.1f}s.mp4"
    ep.total = dur
    with tempfile.TemporaryDirectory() as tmp:
        wav = str(Path(tmp) / "mix.wav")
        sf.write(wav, mix, audio.SR)
        core.render(ep, wav, str(out))
    used = [e for e in events if e["t"] < cut]
    worst = max((abs(e["frame_err"]) for e in used), default=0.0)
    print(f"样片：{out}（切在第 {beat} 拍 {cut:.2f}s，{len(used)} 个音效，最大音画偏差 {worst:.2f} 帧）")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.2", "-i", str(out), "-frames:v", "1",
                    str(out_dir / "样片_封面帧.png")], check=True)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--sample" in args:
        keys = [a for a in args if a in B.MODS] or ["01"]
        sample(keys[0], float(args[args.index("--sample") + 1]))
    else:
        B.main()
