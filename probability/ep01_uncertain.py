"""01 不确定的世界：降水概率 70%，没下雨，就是天气预报错了吗？

样片阶段只完成前 3 镜（钩子 → 开放回路 → 情境铺垫起点）；其余小节为占位，正片前补齐。
"""

from adler import kit as K
from adler.core import Bubble, Custom, Fig, Icon, Label, Pops, Shot, Spark

from . import art as A
from .common import BOOK, episode

ACC = "#3E7CB1"
REFS = [BOOK, "Gigerenzer et al. (2005). “A 30% chance of rain tomorrow”. Risk Analysis."]


def build():
    shots = [
        # 0–4 秒：钩子——天气 App 写着 70%，结果是大晴天，盖章“报错了？”
        Shot(2, "", "互动提问", [
            Pops("明天 降水 概率 【70%】", 540, 450, 84, at=0, step=1),
            Custom(A.weather, x=540, y=850, at=0, enter="pop", flip=4, stamp=6),
            Spark(540, 780, at=4, colors=[K.GOLD, K.PAPER], sfx="wood_high"),
            Label("结果：没下雨", 540, 1235, 46, at=4, fill=K.RED),
        ], hits=[(0, "kick", 0.7, "开场"), (6, "rim", 1.0, "盖章：报错了？")], punch=0.025, flashes=[0],
            shake=[(6, 10.0)], note="钩子：70% 却是晴天，预报错了吗"),
        # 4–8 秒：开放回路——这个 70% 到底在说什么？
        Shot(2, "看到最后|你会读懂这个70%", "开放回路", [
            Icon("question", 540, 720, 300, color=ACC, at=0, sfx="tom"),
            Spark(540, 720, at=0),
            Pops("70% 到底 在说 【什么】？", 540, 1050, 72, at=2, step=1),
        ], text_beat=0, note="许诺结尾揭晓 70% 的真正含义"),
        # 8–17 秒：情境——早上出门，带伞还是不带？
        Shot(4, "早上出门|伞带还是不带？", "生活情境", [
            Icon("door", 250, 900, 360, color=ACC, at=0, enter="fade"),
            Fig(560, A.GROUND_Y, 320, at=0, pose="stand", mood="worried", hair="short", sfx="wood_low"),
            Bubble("带伞吗？", 720, 700, 44, at=2, think=True, sfx="wood_high"),
            Custom(lambda c, g, t, d: A.umbrella(c, 0, 0, 200), x=850, y=920, at=3, enter="pop", sfx="pop"),
        ], draw=A.ground, note="出门前犹豫带不带伞"),
        Shot(34, "", "样片占位", [], note="正片前补齐：drop 概念落版、机制、研究证据、质疑与边界、片尾"),
    ]
    return episode(1, "uncertain", "不确定的世界", "降水概率70%没下雨，是预报错了吗？", ACC, shots, REFS,
                   "70%没下雨|是【预报错了】？",
                   ["“不确定的世界”对应原书第一章。天气 App 画面与出门带伞为生活情境。",
                    "Gigerenzer 等 (2005, Risk Analysis)：多国受访者对“30% 降水概率”的理解分歧很大（时间、面积、天数等解释）。"])
