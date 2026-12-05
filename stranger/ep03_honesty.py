"""03 拒绝撒谎：为什么在公司说句真话这么难？"""

from adler import kit as K
from adler.core import Arrow, Bubble, Card, Counter, Fig, Glow, Label, Shot, Spark

from . import art as A
from .common import NOVEL, drop, end_shot, episode, hook, payoff, quote

ACC = "#3E8E7E"
GROUND = A.GROUND_Y
REFS = [NOVEL, "Camus, A. (1955). 《局外人》美国版序言.",
        "DePaulo et al. (1996). Lying in everyday life. JPSP."]


def build():
    shots = [
        hook("说 句 真话|怎么 就 【这么难】？", [
            Fig(250, GROUND, 290, at=0, pose="point", mood="calm", color=K.OTHER, hair="cap", enter="none"),
            Fig(830, GROUND, 290, at=0, pose="stand", mood="smile", hair="short", face=-1, enter="none"),
            Bubble("方案怎么样？", 300, 790, 42, at=6, sfx="wood_high"),
            Bubble("挺好的！", 800, 790, 42, at=7, sfx="rim"),
        ], draw=A.ground),
        Shot(2, "心里想：一般般|嘴上说：挺好的", "灵魂拷问", [
            Fig(540, GROUND, 300, at=0, pose="stand", mood="smile", hair="short", enter="none"),
            Bubble("一般般……", 760, 620, 44, at=2, think=True, sfx="wood_high"),
            Label("嘴上：挺好的！", 300, 760, 44, at=4, fill=ACC),
            Spark(300, 760, at=4, sfx="ding"),
        ], draw=A.ground, text_beat=0, note="开放回路：心口不一"),
        Shot(4, "点头、夸PPT、陪笑|一天下来，演了好几场", "情境演绎", [
            Card("早会：嗯嗯好的", 330, 480, 44, at=0, rot=-3, sfx="wood_high"),
            Card("同事的PPT：真棒！", 750, 640, 44, at=2, rot=2, sfx="wood_high"),
            Card("领导的笑话：哈哈哈", 330, 800, 44, at=4, rot=-2, sfx="wood_high"),
            Card("朋友婚礼：好感动", 750, 960, 44, at=6, rot=3, sfx="wood_high"),
            Label("一天下来，演了好几场", 540, 1140, 48, at=10, fill=K.RED, sfx="kick"),
        ], shake=[(10, 8.0)], note="一天里的小演出"),
        drop("拒绝撒谎", "默尔索的“不合群”", "默尔索最不合群的地方|是不肯说一句假话", "不装 不夸 不表演", size=160),
        Shot(4, "玛丽问：你爱我吗？|他说：大概不爱吧", "原书 · 第一部", [
            Card("玛丽：你爱我吗？", 330, 480, 46, at=0, rot=-3, sfx="wood_low"),
            Label("这话没什么意义，大概不爱", 650, 640, 40, at=4, fill=ACC, sfx="rim"),
            Card("玛丽：那你娶我吗？", 330, 820, 46, at=8, rot=2, sfx="wood_low"),
            Label("你想的话，就结", 700, 980, 42, at=12, fill=ACC, sfx="rim"),
        ], note="玛丽两问，默尔索照实回答"),
        Shot(4, "法官问：你后悔吗？|他说：更多是厌烦", "原书 · 第二部", [
            Card("法官：你后悔吗？", 330, 460, 46, at=0, rot=-2, sfx="wood_low"),
            Label("与其说后悔，不如说厌烦", 640, 610, 40, at=3, fill=ACC, sfx="rim"),
            Card("说谎不只是说不存在的事，|更是说得比事实多、|表达得比感受多。", 540, 860, 40, at=8, sfx="wood_low"),
            Label("—— 加缪，1955 序言", 680, 1060, 36, at=12, fill=K.DARK, sfx="ding"),
        ], note="不肯说后悔；加缪对“说谎”的定义"),
        Shot(4, "科学家真的数过：|普通人一天撒几次谎", "研究证据 · DePaulo 1996", [
            Counter(0, 77, 320, 580, 170, at=0, land=4, sub="名大学生"),
            Counter(0, 70, 760, 580, 170, at=4, land=8, sub="名社区居民", color=ACC),
            Label("连续一周，每天记下说过的谎", 540, 920, 42, at=11, fill=K.DARK, sfx="ding"),
        ], research=True, punch=0.02, flashes=[4], note="二次钩子：撒谎日记"),
        Shot(4, "大学生平均每天约2次|社区居民约1次", "研究证据 · DePaulo 1996", [
            Counter(0, 2, 320, 620, 220, at=0, land=4, sub="次/天 · 大学生"),
            Counter(0, 1, 760, 620, 220, at=4, land=8, sub="次/天 · 社区居民", color=ACC),
            Label("大多被认为“不严重”", 540, 960, 44, at=11, fill=K.RED, sfx="rim"),
        ], research=True, note="数字落定"),
        Shot(4, "嘴上和心里差得越远|人往往越累", "照见自己", [
            Card("嘴上：|都行、挺好、没问题", 300, 640, 42, at=0, rot=-3, sfx="wood_low"),
            Card("心里：|……", 790, 640, 42, at=4, rot=3, fill="#E3E6EE", sfx="wood_low"),
            Arrow((470, 760), (690, 760), at=6, color=K.RED, sfx="wood_high"),
            Label("差距越大，越耗神", 540, 960, 46, at=10, fill=K.RED, sfx="kick"),
        ], note="心口落差（示意）"),
        quote("真诚", "真话 不必 【刺人】|但 别 【骗自己】"),
        Shot(4, "常见质疑：他的“真”|也伤过人", "常见质疑", [
            Card("他替邻居写信，|骗来邻居的情妇", 330, 480, 42, at=0, rot=-3, sfx="wood_low"),
            Label("她因此挨了打", 760, 560, 40, at=3, fill=K.RED, sfx="rim"),
            Label("真诚 ≠ 对后果无所谓", 540, 720, 44, at=6, fill=ACC, sfx="ding"),
            Card("后续 1000 人调查：|六成人当天一个谎都没说，|谎话集中在少数人", 540, 950, 38, at=9, rot=2, sfx="wood_low"),
        ], note="质疑：默尔索的冷漠伤人；谎言分布偏斜"),
        payoff("别多说一分|你没有的感受", "说 你 【真有】 的 感受", els=[
            Glow(540, 960, 300, at=0), Fig(540, GROUND, 260, at=2, pose="wave", mood="smile", hair="short", sfx="wood_high")]),
        end_shot(3, REFS, "明天说一句真实看法|客气，但是真的"),
    ]
    return episode(3, "honesty", "拒绝撒谎", "为什么在公司说句真话这么难？", ACC, shots, REFS,
                   "为什么在公司|说句【真话】这么难？", [
                       "玛丽问爱不爱她，默尔索说这话没有意义、但好像不爱；问是否结婚，他说无所谓、她想的话就结（第一部第五章）。"
                       "预审法官问是否后悔，他说与其说后悔，不如说感到某种厌烦（第二部）。",
                       "加缪 1955 年美国版序言：主人公拒绝说谎；说谎不只是说不存在的事，更是说得比事实多、表达比感受多（意译）。",
                       "DePaulo 等（1996, JPSP）：77 名大学生与 70 名社区居民记一周社交与谎言日记，平均每天约 2 次与约 1 次；参与者多不认为自己的谎严重。",
                       "质疑：默尔索替雷蒙写信诱骗其情妇，后者遭殴打（第一部）。Serota 等（2010）调查 1000 名美国成年人：约 60% 报告当天没说谎，谎言集中于少数人。",
                       "“心口差距越大越耗神”为示意，相关概念见情绪劳动中的“表层扮演”研究；片尾小练习为生活建议。",
                   ], tags="#真诚 #职场")
