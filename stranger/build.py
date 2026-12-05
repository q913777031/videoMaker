"""加缪《局外人》8 讲：复用阿德勒系列引擎（adler.core / adler.build）与光效层（adler.fx）。

用法与 adler.build 相同，例如：
    python3 -m stranger.build                # 渲染全部 8 讲到 out/stranger/epXX/
    python3 -m stranger.build 02 --sheet     # 逐镜联系表
    python3 -m stranger.build --verify       # 核验成片
    python3 -m stranger.build --publish      # 交付到 videos/stranger/（含合集图与 1080×1080 封面）
"""

from adler import build as B
from adler import core

core.SERIES.update(name="加缪《局外人》", count="8讲", prefix="局外人", tagline="上班上到麻木，人生还有意义吗")
B.PKG = "stranger"
B.OUT = B.ROOT / "out" / "stranger"
B.MODS = {"01": "ep01_stranger", "02": "ep02_absurd", "03": "ep03_honesty", "04": "ep04_judgment",
          "05": "ep05_present", "06": "ep06_revolt", "07": "ep07_indifference", "08": "ep08_sisyphus"}

if __name__ == "__main__":
    B.main()
