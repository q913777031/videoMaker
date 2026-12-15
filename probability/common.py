"""《了不起的概率思维》系列共用：品牌标题、参考资料、Episode 构造。"""

from adler.core import Episode

BRAND = "Vibe知识大赏"
BOOK = "项舒杨（2026）.《了不起的概率思维：从贝叶斯到大语言模型》. 中国纺织出版社."
TAGS = "#了不起的概率思维 #概率 #思维方式 #读书 #打工人"


def episode(no, key, concept, title, acc, shots, refs, cover_title, notes, tags="", land_shot=2) -> Episode:
    """统一发布标题（Vibe知识大赏｜片名）、话题与封面取景（drop 镜头）。"""
    return Episode(no, key, concept, title, acc, shots, refs=refs, publish_title=f"{BRAND}｜{title}",
                   hashtags=f"{TAGS} {tags}".strip(), cover_title=cover_title, cover_sub=f"概率思维 · {concept}",
                   cover_shot=3, cover_t=1.6, notes=notes, land_shot=land_shot, beat_punch=0.022).build()
