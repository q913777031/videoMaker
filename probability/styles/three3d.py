"""风格 B · 真 3D：写 timeline.json（实测拍点），调用 ac3d/render.cjs 用无头 Chromium 逐帧渲染 web3d/ 页面，再混入配乐与音效。

用法：python3 -m probability.styles.three3d [--still 1.5,3.6]
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from adler import core

from . import common as C

WEB = Path(__file__).resolve().parent / "web3d"
PAGE = "probability/styles/web3d/index.html"


def timeline():
    data = dict(beats=[core.BEATS[i]["t"] for i in range(C.CUT_BEAT + 4)], end=C.dur(),
                chips=C.CHIPS, captions=[[a, b, s] for a, b, s in C.CAPTIONS])
    (WEB / "timeline.json").write_text(json.dumps(data), encoding="utf-8")


def main():
    timeline()
    args = sys.argv[1:]
    render = str(core.ROOT / "ac3d" / "render.cjs")
    if "--still" in args:
        d = C.OUT / "stills" / "B_3d"
        subprocess.run(["node", render, "--page", PAGE, "--stills", str(d), args[args.index("--still") + 1]], check=True)
        return
    C.OUT.mkdir(parents=True, exist_ok=True)
    out = C.OUT / "样片_B_真3D.mp4"
    with tempfile.TemporaryDirectory() as tmp:
        silent = Path(tmp) / "v.mp4"
        subprocess.run(["node", render, "--page", PAGE, "--video", str(silent), "--workers", "4"], check=True)
        C.mux(silent, out)
    print(out)


if __name__ == "__main__":
    main()
