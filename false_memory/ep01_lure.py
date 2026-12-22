"""《你刚刚记错了一个词》：DRM 词表互动实验 + 虚假记忆原理 + 生活情境（28 小节，约 63 秒）。"""

from adler import kit as K
from adler.core import Big, Bubble, Counter, Custom, Episode, Fig, Label, Pops, Shot, Spark
from scarcity import art as S

from . import art as A

ACC = "#4B4E9E"
REFS = ["Roediger & McDermott (1995). Creating false memories. J. Exp. Psychol.: LMC, 21(4), 803–814.",
        "McDermott & Watson (2001). The rise and fall of false recall. J. Mem. Lang., 45, 160–176."]


def build():
    beats = lambda ks, name, gain, note: [(k, name, gain, note) for k in ks]  # noqa: E731
    shots = [
        Shot(2, "", "互动小实验", [
            Pops("记住 这 【10个词】|你会 【记错】 一个", 540, 560, 104, at=0, step=1),
            Custom(A.fan, x=540, y=1000, at=0, enter="none"),
        ], hits=[(0, "kick", 0.8, "开场")], flashes=[0], punch=0.025, note="挑战：十张背面朝上的词卡"),
        Shot(3, "", "只放一遍", [
            Custom(A.flip_words, x=540, y=740, at=0, enter="none"),
            Pops("记住 了吗？", 540, 740, 110, at=10, step=1, color=K.PAPER),
        ], hits=beats(range(10), "wood_high", 0.9, "翻词"), punch=0.015, note="一拍一词，十个词依次独占画面"),
        Shot(3, "", "凭第一反应", [
            Pops("刚才 有没有|【睡觉】？", 540, 520, 116, at=0, step=1),
            Custom(A.options, x=540, y=870, at=3, enter="none", b0=3),
            Custom(S.countdown, x=540, y=1130, at=4, enter="none", b0=4, step=2, r=92),
        ], hits=[(3, "pop", 0.8, "选项"), (4, "wood_high", 0.9, "3"), (6, "wood_high", 0.9, "2"),
                 (8, "rim", 1.0, "1"), (10, "kick", 0.9, "时间到")], punch=0.02, shake=[(10, 10.0)],
            note="提问 + 3 秒倒计时二选一"),
        Shot(2, "这个词|从头到尾没出现过", "揭晓", [
            Big("没有！", 540, 680, 270, at=0, sfx="kick", rays=True, glow=True, shine=True, spark=True, color=K.RED,
                note="揭晓（音乐 drop）"),
            Label("不信？回放给你看", 540, 1080, 56, at=4, sfx="rim"),
        ], punch=0.035, flashes=[0], shake=[0], note="drop：没有！"),
        Shot(2, "全部的词都在这|倒回去也找不到它", "回放", [
            Custom(A.replay, x=540, y=790, at=0, enter="none"),
        ], hits=beats(range(5), "wood_high", 0.8, "翻开") + [(5, "kick", 0.9, "睡觉 0 次")], text_beat=0,
            shake=[(5, 10.0)], note="十个词两两翻开，末尾亮出“睡觉：0 次”"),
        Shot(2, "可每一个词|都在暗示“睡觉”", "为什么", [
            Custom(A.web, x=540, y=800, at=0, enter="fade"),
            Spark(540, 800, at=5, sfx="ding"),
        ], hits=[(0, "tom", 0.7, "联想汇聚"), (2, "wood_low", 0.7, "联想汇聚"), (4, "wood_low", 0.7, "联想汇聚")],
            text_beat=0, note="联想网把没出现的词点亮"),
        Shot(3, "大脑更擅长记大意|缺的细节，它会自己补", "机制示意", [
            Custom(A.puzzle, x=540, y=720, at=0, enter="fade"),
            Spark(540, 720, at=4),
            Label("大脑补的", 540, 862, 46, at=6, fill=K.RED, sfx="pop"),
            Pops("这叫 【虚假记忆】", 540, 1180, 80, at=8, step=1),
        ], hits=[(0, "tom", 0.6, "拼图"), (2, "wood_low", 0.6, "缺一块"), (4, "kick", 0.9, "补上假拼图")],
            shake=[(4, 10.0)], note="拼图缺一块，大脑补进一只原本没有的猫"),
        Shot(3, "马上默写时，没出现的词|平均 40% 被写了出来", "研究证据", [
            Counter(0, 40, 540, 540, 220, at=0, land=4, suffix="%", sub="1995 年实验：平均误忆率"),
            Custom(A.sheets, x=540, y=960, at=0, enter="none"),
            Custom(A.source, x=540, y=1195, at=1, text="Roediger & McDermott, 1995 · 实验一（英文词表，每组 12 词）"),
        ], hits=beats(range(5, 9), "rim", 0.8, "答卷变红"), research=True, text_beat=0,
            note="数字滚到 40%，十张答卷四张变红（示意）"),
        Shot(2, "吵架时各执一词|可能谁都没撒谎", "情境演绎", [
            Fig(280, 1200, 440, at=0, pose="point", color=K.HERO, mood="angry", hair="short", face=1),
            Fig(800, 1200, 440, at=0, pose="point", color=K.RED, mood="angry", hair="long", face=-1),
            Bubble("你明明说过！", 330, 480, 60, at=1, sfx="wood_high", tail=(0, 1)),
            Bubble("我从没说过！", 750, 620, 60, at=3, sfx="wood_low", tail=(0, 1)),
        ], hits=[(0, "kick", 0.8, "二次钩子"), (5, "rim", 0.8, "僵住")], text_beat=0, draw=S.ground, punch=0.025,
            note="两人争执，都坚信自己记得对"),
        Shot(2, "", "所以", [
            Pops("不是 他 在骗你|是 【记忆】|在骗 你们", 540, 780, 124, at=0, step=1),
        ], hits=[(0, "kick", 0.6, "金句")], punch=0.025, note="金句逐词砸出"),
        Shot(2, "重要的事|别靠记，当场写下来", "小方法", [
            Custom(A.big_memo, x=540, y=780, at=0, enter="pop", b0=1, title="说好的事",
                   items=["周六 3 点见", "蛋糕你来买", "房租 5 号转"]),
            Spark(540, 780, at=5, sfx="clap"),
        ], hits=beats(range(1, 4), "wood_high", 0.8, "写下一条"), text_beat=0, punch=0.02, note="便签逐条写下"),
        Shot(2, "", "评论区见", [
            Pops("你刚才 选了|【有】 吗？", 540, 600, 132, at=0, step=1),
            Label("选了“有” · 扣 1", 540, 890, 64, at=4, fill=K.HERO, sfx="pop"),
            Label("没上当 · 扣 2", 540, 1030, 64, at=5, fill=K.RED, sfx="pop"),
            Custom(A.source, x=540, y=1420, at=5, text="参考：Roediger & McDermott 1995；McDermott & Watson 2001"),
            Custom(A.source, x=540, y=1465, at=5, text="词表为本片改编，不是每个人都会记错"),
        ], hits=[(0, "cymbal", 0.5, "片尾"), (8, "kick", 0.55, "收尾一击")], punch=0.02, note="回到开头的选择，引导评论"),
    ]
    return Episode(1, "lure", "虚假记忆", "你刚刚记错了一个词", ACC, shots, refs=REFS,
                   publish_title="Vibe知识大赏｜你刚刚记错了一个词",
                   hashtags="#记忆力测试 #互动挑战 #心理学 #冷知识 #你敢测吗",
                   cover_title="你会记错|【一个词】", cover_sub="敢不敢测？只要 10 秒", beat_punch=0.022,
                   notes=["40% 为 Roediger & McDermott (1995) 实验一中未呈现关键词的平均自由回忆率（12 词英文词表）；实验二为 55%。",
                          "词表按该范式的“sleep”词表思路改编为 10 个中文词，未经常模测试；片中 40% 不代表本片观众的中招率，片尾已注明。",
                          "每词约 0.53 秒；McDermott & Watson (2001) 报告误忆率在约 250 毫秒处最高，1 秒以上随时长下降。",
                          "拼图与十张答卷为示意；争执情境为演绎，实际争执中也可能确有人说谎。"]).build()
