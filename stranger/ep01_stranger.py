"""01 局外人：为什么上班上到最后，什么都无所谓了？

从上班族的麻木切入，讲加缪《局外人》（1942）的故事与“荒诞”，结尾给出《西西弗神话》的回答与一个今晚能做的小练习。
"""

from adler import kit as K
from adler.core import (W, Big, Bubble, Card, Custom, Fig, Glow, Icon, Label, Pops, Rays, Shot, Spark, Episode)
from scarcity import art as SA

from . import art as A

ACC = "#B5562E"
GROUND = A.GROUND_Y
BRAND = "Vibe知识大赏"
TITLE = "为什么上班上到最后，什么都无所谓了？"
TAGS = "#局外人 #加缪 #存在主义 #读书 #打工人 #人生意义"
REFS = ["Camus, A. (1942). L'Étranger（《局外人》）.",
        "Camus, A. (1942). Le Mythe de Sisyphe（《西西弗神话》）.",
        "Daoud, K. (2013).《默尔索案调查》."]


def end_shot(refs, tip, care, bars=2) -> Shot:
    """片尾：参考资料 + 今晚的小练习 + 关怀提示；最后一击落在原曲最后一个强拍。"""

    def draw(g):
        c = g.c
        a = g.p(0, 0.5)
        K.text(c, "参考资料", W / 2, 450, 48, "serif_black", K.INK, a)
        K.seg(c, W / 2 - 60, 506, W / 2 + 60, 506, g.acc, 6, a)
        y = 580
        for i, r in enumerate(refs):
            ai = g.p(0.5 + i * 0.5, 0.5)
            for ln in K.wrap_lines(r, 32, 900, "sans_medium"):
                K.text(c, ln, W / 2, y, 32, "sans_medium", K.INK2, ai)
                y += 48
            y += 22
        ap = g.p(3, 0.5)
        K.text(c, "今晚试试", W / 2, 960, 34, "sans_medium", K.INK3, ap)
        for j, ln in enumerate(tip.split("|")):
            K.text(c, ln, W / 2, 1040 + j * 76, 54, "serif_black", g.acc, ap)
        K.text(c, care, W / 2, 1230, 30, "sans_medium", K.INK2, g.p(5, 0.5))

    return Shot(bars, "", "参考资料", [], draw=draw, note="参考资料、小练习与关怀提示",
                hits=[(0, "cymbal", 0.5, "片尾落版"), (4 * bars, "kick", 0.55, "原曲最后一击")])


def build():
    shots = [
        # 0–4 秒 钩子：反常识问题逐词砸下，工位上瘫坐的人
        Shot(2, "", "灵魂拷问", [
            Pops("上班 上到 最后|什么 都 【无所谓】 了？", 540, 520, 92, at=0, step=1),
            Custom(SA.laptop, x=660, y=930, at=0, enter="fade", w=420, h=270, p0=0.12, p1=0.14, b0=0, b1=8,
                   title="周报.docx"),
            Fig(250, GROUND, 290, at=0, pose="sit_sad", mood="flat", hair="short", enter="none"),
        ], draw=A.ground, hits=[(0, "kick", 0.7, "开场")], punch=0.025, flashes=[0], note="钩子：问题砸出，工位瘫坐"),
        # 4–8 秒 开放回路：1942 年的小说，看到最后有答案
        Shot(2, "八十年前的小说|结尾给了答案", "名著普及", [
            Glow(540, 720, 360, at=0),
            Icon("book", 540, 720, 280, color=ACC, at=0, sfx="wood_low"),
            Label("1942", 540, 930, 52, at=2, fill=ACC, sfx="wood_high"),
            Icon("question", 760, 540, 150, color=K.RED, at=4, sfx="ding"),
            Spark(760, 540, at=4),
        ], text_beat=0, note="开放回路：一本书 + 问号"),
        # 8–17 秒 情境：起床—地铁—工位—午饭—地铁—睡觉，周一到周六；最后冒出“为什么？”
        Shot(4, "起床、通勤、上班、睡觉|周一到周六，同一个节奏", "原书 · 《西西弗神话》", [
            Custom(A.routine, x=540, y=780, at=0, enter="none"),
        ], hits=[(i, "wood_high", 0.75, f"节点：{A.ROUTINE[i]}") for i in range(6)]
            + [(6 + i, "rim" if i % 2 else "shaker", 0.7, A.DAYS[i]) for i in range(6)]
            + [(12, "kick", 0.9, "为什么？")], flashes=[12], shake=[(12, 10.0)], punch=0.02,
            note="通勤循环转圈，最后砸出“为什么？”"),
        # 17.14 秒 drop：概念落版
        Shot(4, "加缪写了个小职员默尔索|对什么都说“无所谓”", "原书 · 核心人物", [
            Big("局外人", 540, 600, 180, at=0, sfx="kick", sub="L'Étranger · 加缪 1942", rays=True, glow=True,
                shine=True, spark=True, note="概念落版（音乐 drop）"),
            Spark(540, 600, at=3, sfx="wood_high"),
            Pops("无所谓 都一样 随便吧", 540, 1000, 64, at=6, step=2, gap=30),
        ], punch=0.035, flashes=[0], shake=[0], note="drop：局外人砸下，三句口头禅弹出"),
        # 机制 1：小说第一句
        Shot(4, "小说第一句：|“今天，妈妈死了。”", "原书 · 第一部", [
            Card("电报|母亡。明日葬。专此通知。", 620, 560, 48, at=0, enter="pop", rot=-3, sfx="wood_low"),
            Fig(250, GROUND, 300, at=2, pose="stand", mood="flat", hair="short", sfx="wood_low"),
            Bubble("也许是昨天，|我不知道。", 560, 860, 44, at=6, think=True, sfx="wood_high"),
            Label("葬礼上，他没哭", 780, 1060, 44, at=11, fill=K.RED, sfx="rim"),
        ], draw=A.ground, note="电报落下，默尔索面无表情"),
        # 机制 2：升职、求婚、交朋友——都无所谓
        Shot(4, "调去巴黎、求婚、交朋友|他的回答都是：无所谓", "原书 · 第一部", [
            Card("老板：调你去巴黎？", 380, 470, 42, at=0, rot=-2, sfx="wood_low"),
            Label("都一样", 820, 470, 46, at=2, fill=ACC, sfx="rim"),
            Card("玛丽：我们结婚吧？", 380, 690, 42, at=4, rot=2, sfx="wood_low"),
            Label("都行", 820, 690, 46, at=6, fill=ACC, sfx="rim"),
            Card("邻居：做我朋友？", 380, 910, 42, at=8, rot=-2, sfx="wood_low"),
            Label("无所谓", 820, 910, 46, at=10, fill=ACC, sfx="rim"),
            Label("像在看别人的人生", 540, 1110, 48, at=13, fill=K.RED, sfx="kick"),
        ], shake=[(13, 8.0)], note="三问三答，全是无所谓"),
        # 20 小节 二次钩子：烈日、枪响、审判
        Shot(4, "更可怕的是：他开枪杀了人|法庭却总盯着他没哭", "原书 · 第二部", [
            Glow(780, 480, 260, at=0, color=K.GOLD, alpha=0.4),
            Icon("sun", 780, 480, 200, color=K.GOLD, at=0, sfx="kick"),
            Label("海滩 · 烈日 · 枪响", 330, 480, 44, at=2, fill=K.DARK, sfx="rim"),
            Icon("scale", 540, 760, 200, color=K.INK2, at=6, sfx="wood_low"),
            Card("葬礼上没哭", 230, 1000, 40, at=8, rot=-3, sfx="rim"),
            Card("守灵时抽烟", 540, 1000, 40, at=10, rot=2, sfx="rim"),
            Card("第二天看喜剧", 850, 1000, 40, at=12, rot=-2, sfx="rim"),
            Label("判处死刑", 540, 1160, 56, at=14, fill=K.RED, sfx="kick"),
        ], punch=0.025, flashes=[0, 14], shake=[(14, 12.0)], note="二次钩子：烈日枪响，法庭列罪状"),
        # 证据：加缪 1955 年序言
        Shot(4, "加缪亲口解释：|他被判刑，是因为不肯演戏", "加缪 · 1955 年美国版序言", [
            Glow(540, 680, 420, at=0, alpha=0.25),
            Card("在我们的社会里，|任何在母亲葬礼上不哭的人，|都可能被判死刑。", 540, 680, 50, at=0, sfx="wood_low"),
            Label("—— 加缪，1955", 680, 920, 38, at=4, fill=K.DARK, sfx="ding"),
            Label("他拒绝说谎，也拒绝表演", 540, 1090, 46, at=9, fill=ACC, sfx="rim"),
            Spark(540, 1090, at=9),
        ], research=True, note="加缪序言原话"),
        # 照见职场：我们每天也在演
        Shot(4, "我们每天也在演：|点头、收到、鼓掌、点赞", "照见自己", [
            Custom(A.masks, x=540, y=740, at=0, enter="none"),
            Label("演久了，就麻木了", 540, 1120, 50, at=11, fill=K.RED, sfx="kick"),
        ], hits=[(0, "wood_high", 0.8, "开会点头"), (2, "wood_high", 0.8, "群里收到"), (4, "wood_high", 0.8, "年会鼓掌"),
                 (6, "ding", 0.8, "朋友圈点赞"), (8, "shaker", 0.7, "面具摇晃")], shake=[(11, 8.0)],
            note="四张职场面具，摇摇晃晃"),
        # 金句（字幕留空）
        Shot(2, "", "金句", [
            Big("麻木", 540, 600, 200, at=0, sfx="kick", glow=True, spark=True),
            Pops("不是 你 坏掉 了|是 你 【演累】 了", 540, 980, 76, at=1, step=1),
        ], punch=0.03, shake=[0], note="金句：麻木不是坏掉，是演累了"),
        # 34 小节 质疑与边界
        Shot(4, "常见质疑：这是教人躺平？|不，加缪反对的是自欺", "常见质疑", [
            Card("误读：默尔索|是躺平榜样？", 330, 500, 44, at=0, rot=-3, sfx="wood_low"),
            Icon("cross", 560, 430, 90, color=K.RED, at=2, sfx="rim"),
            Label("荒诞 ≠ 放弃，要清醒地活", 640, 690, 42, at=4, fill=ACC, sfx="ding"),
            Card("另一种批评：|被杀的阿拉伯人|连名字都没有", 540, 920, 40, at=8, rot=2, sfx="wood_low"),
            Label("达乌德《默尔索案调查》补上了他的名字", 540, 1140, 34, at=11, fill=K.DARK, sfx="wood_high"),
        ], note="质疑：不是躺平；后殖民视角的批评"),
        # 38 小节 回报：西西弗是幸福的
        Shot(2, "加缪的答案：|推石头的人，也可以幸福", "原书 · 《西西弗神话》", [
            Rays(540, 960, 560, at=0, alpha=0.2),
            Custom(A.sisyphus, x=540, y=960, at=0, enter="fade"),
            Pops("要 想象|西西弗 是 【幸福】 的", 540, 500, 84, at=0, step=1),
            Spark(540, 840, at=6, sfx="clap"),
        ], text_beat=0, punch=0.025, note="回报：推石头的西西弗在笑"),
        end_shot(REFS, "写下今天一件|不是演给别人看的事", "若长期麻木、失眠、提不起劲，请找专业人士聊聊"),
    ]
    return Episode(1, "stranger", "局外人", TITLE, ACC, shots, refs=REFS, publish_title=f"{BRAND}｜{TITLE}",
                   hashtags=TAGS, cover_title="上班上到最后|什么都【无所谓】了？", cover_sub="加缪《局外人》 · 名著普及",
                   cover_shot=3, cover_t=1.6, land_shot=2, beat_punch=0.022, notes=[
                       "《局外人》（L'Étranger，1942）：默尔索为阿尔及尔一家公司的职员；开篇“今天，妈妈死了。也许是昨天，我不知道。”；"
                       "电报“母亡。明日葬。专此通知。”；老板提出调往巴黎、玛丽求婚、邻居雷蒙要交朋友，他都表示无所谓；"
                       "海滩烈日下开枪杀死一名阿拉伯人；庭审中检察官大谈他在葬礼上没哭、守灵时抽烟、次日与玛丽看喜剧片；被判死刑。",
                       "“在我们的社会里，任何在母亲葬礼上不哭的人，都可能被判死刑”出自加缪 1955 年为美国版所写序言（译文各版本略有差异）；"
                       "序言称主人公被判刑是因为“不玩这个游戏”、拒绝说谎。",
                       "起床、电车、办公室、吃饭……“某一天，‘为什么’的问题冒出来”出自《西西弗神话》（1942）“荒诞与自杀”一节；片中改写为现代通勤情境。"
                       "“应当想象西西弗是幸福的”为该书结尾句。",
                       "质疑：达乌德《默尔索案调查》（阿尔及利亚 2013 / 法国 2014，2015 年龚古尔首部小说奖）以被害者弟弟的视角为无名的阿拉伯人命名（穆萨），"
                       "是后殖民批评的代表。“荒诞≠放弃”为加缪在《西西弗神话》中的立场（反抗、自由、激情）。",
                       "职场面具、通勤循环为情境示意；片尾小练习为生活建议，非研究结论；长期麻木可能与倦怠或抑郁相关，提示寻求专业帮助。",
                   ]).build()
