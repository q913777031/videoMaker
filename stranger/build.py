"""加缪《局外人》单讲普及：复用阿德勒系列引擎（adler.core / adler.build）与光效层（adler.fx）。

用法与 adler.build 相同，例如：
    python3 -m stranger.build 01 --sheet     # 逐镜联系表
    python3 -m stranger.build                # 渲染成片到 out/stranger/ep01/
    python3 -m stranger.build --verify       # 核验成片
    python3 -m stranger.build --publish      # 交付到 videos/stranger/
"""

from adler import build as B
from adler import core

core.SERIES.update(name="名著普及", count="加缪《局外人》", prefix="局外人", tagline="上班上到麻木，人生还有意义吗")
B.PKG = "stranger"
B.OUT = B.ROOT / "out" / "stranger"
B.MODS = {"01": "ep01_stranger"}

if __name__ == "__main__":
    B.main()
