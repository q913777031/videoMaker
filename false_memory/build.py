"""《你刚刚记错了一个词》（虚假记忆互动单集）：复用阿德勒系列引擎（adler.core / adler.build）。

    python3 -m false_memory.build              # 渲染到 out/false_memory/ep01/
    python3 -m false_memory.build --sheet      # 逐镜联系表
    python3 -m false_memory.build --verify     # 核验成片
    python3 -m false_memory.build --publish    # 交付到 videos/false_memory/

与 92.6 秒的系列片不同，本片在第 28 小节的实测强拍收尾（约 63 秒），之后接引擎的混响尾音。
"""

from adler import build as B
from adler import core

from . import art

BARS = 28

core.SERIES.update(name="记忆小实验", count="1分钟", prefix="记忆小实验", tagline="你的记忆会骗你")
core.LAST_BAR = BARS
core.MUSIC_END = core.BEATS[BARS * 4]["t"] + 0.3
core.END = core.MUSIC_END + 2.9
core.SECTION_BARS = (8, 20, 24)
core.draw_header = art.header          # 揭晓前页眉不出现概念名，避免剧透
core.cover = art.cover

B.PKG = "false_memory"
B.OUT = B.ROOT / "out" / "false_memory"
B.MODS = {"01": "ep01_lure"}

if __name__ == "__main__":
    B.main()
