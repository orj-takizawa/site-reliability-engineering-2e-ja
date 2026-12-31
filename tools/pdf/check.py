"""作った PDF に、本文の抜けや崩れがないかを調べる。

build.py --check から使う。Sphinx が読み込んだ原稿（doctree）と、PDF から取り出した文字を
照合する。typst_builder.py と book.typ を通ったあとの結果を見るので、変換の漏れも見つかる。
"""

import pickle
import re
import unicodedata
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf
from docutils import nodes

MM = 72 / 25.4
# book.typ の margin と同じ値
MARGIN_INSIDE, MARGIN_OUTSIDE = 22 * MM, 20.2 * MM
MARGIN_TOP, MARGIN_BOTTOM = 23 * MM, 18 * MM
TOLERANCE = 2.0  # はみ出しとみなさない幅（pt）。行末の欧文の約物は、少し外に出して組まれる

# 空白と、行末で補われるハイフンは比べない
IGNORED_RE = re.compile(r"[\s\u00ad\u200b-\u200d\u2060\ufeff\-\u2010\u2011]+")
NOTE_MARK_RE = re.compile(r"(?:†\d+)+")
# 「図1-1. 題」のピリオドは、PDF では空きになる
CAPTION_RE = re.compile(r"^\s*([図表][0-9A-Z]+-[0-9]+)[.．]")
INCLUDE_RE = re.compile(r'^#include "(.+)\.typ"$', re.MULTILINE)
# 約物の左右にある空き（字幅に対する割合）。行の端では、この空きが版面の外に出る
BLANKS = {
    **dict.fromkeys("「『（［｛〈《【〔“‘", (0.5, 0)),
    **dict.fromkeys("」』）］｝〉》】〕、。，．”’", (0, 0.5)),
    **dict.fromkeys("・：；", (0.4, 0.4)),
}
USED = "\0"  # 照合の済んだ文字


def normalize(text: str) -> str:
    return IGNORED_RE.sub("", unicodedata.normalize("NFKC", text))


@dataclass
class Page:
    number: int  # PDF の先頭から数えたページ
    text: str = ""
    images: int = 0
    problems: list[str] = field(default_factory=list)


def ink(chars: list[dict]) -> tuple[float, float] | None:
    """空白と約物の空きを除いた、文字の左端と右端。"""
    edges = []
    for char in chars:
        x0, _, x1, _ = char["bbox"]
        if char["c"].isspace():
            continue
        before, after = BLANKS.get(char["c"], (0, 0))
        edges.append((x0 + (x1 - x0) * before, x1 - (x1 - x0) * after))
    return (min(e[0] for e in edges), max(e[1] for e in edges)) if edges else None


def read_page(page: pymupdf.Page) -> Page:
    """柱と脚注の番号を除いた文字を取り出し、はみ出しと文字化けを調べる。"""
    result = Page(page.number + 1, images=len(page.get_image_info()))
    left, right = MARGIN_INSIDE, MARGIN_OUTSIDE
    if result.number % 2 == 0:
        left, right = right, left
    right, bottom = page.rect.width - right, page.rect.height - MARGIN_BOTTOM
    out = []
    for block in page.get_text("rawdict", flags=pymupdf.TEXTFLAGS_TEXT)["blocks"]:
        for line in block["lines"]:
            for span in line["spans"]:
                text = "".join(char["c"] for char in span["chars"])
                if "\ufffd" in text:
                    result.problems.append(f"文字化けがあります: {text.strip()[:40]}")
                if span["chars"][0]["origin"][1] < MARGIN_TOP:
                    continue  # 柱とノンブル
                edges = ink(span["chars"])
                if edges is None:
                    continue
                over = max(left - edges[0], edges[1] - right, span["chars"][0]["origin"][1] - bottom)
                if over > TOLERANCE:
                    result.problems.append(f"版面から {over / MM:.1f}mm はみ出しています: {text.strip()[:40]}")
                if not NOTE_MARK_RE.fullmatch(text.strip()):
                    out.append(text)
    result.text = normalize("".join(out))
    # 字形の番号 0 は、フォントに字形がないときの代わりの記号
    if lacking := sum(char[1] == 0 for span in page.get_texttrace() for char in span["chars"]):
        result.problems.append(f"フォントにない文字が{lacking}字あります")
    for link in page.get_links():
        if link["kind"] in (pymupdf.LINK_GOTO, pymupdf.LINK_NAMED):
            if not 0 <= link.get("page", -1) < page.parent.page_count:
                result.problems.append("飛び先のない内部リンクがあります")
    return result


# ---- 原稿の側 ---------------------------------------------------------------


def text_blocks(node: nodes.Node) -> Iterator[nodes.TextElement]:
    """段落、見出し、コードなど、文字を直接持つ要素を順に返す。"""
    if isinstance(node, (nodes.comment, nodes.raw, nodes.label, nodes.math_block)):
        return
    if isinstance(node, nodes.TextElement):
        yield node
        return
    for child in node.children:
        yield from text_blocks(child)


def block_texts(block: nodes.Element) -> list[str]:
    """段落や見出しの文字列。数式は字形が変わるので、そこで分ける。"""
    parts = [""]

    def collect(node: nodes.Node) -> None:
        if isinstance(node, nodes.Text):
            parts[-1] += node.astext()
        elif isinstance(node, nodes.math):
            parts.append("")
        elif not isinstance(node, (nodes.raw, nodes.comment, nodes.footnote_reference)):
            for child in node.children:
                collect(child)

    collect(block)
    parts[0] = CAPTION_RE.sub(r"\1", parts[0])
    return parts


def expected_texts(doctree: nodes.document) -> list[tuple[str, str]]:
    """PDF にあるはずの文字列を、(照合用, 表示用) の並びで返す。"""
    out = []
    for block in text_blocks(doctree):
        for part in block_texts(block):
            if text := normalize(part):
                out.append((text, " ".join(part.split())))
    return out


# ---- 照合 -------------------------------------------------------------------


def use(page: Page, text: str) -> bool:
    """page に text があれば使用済みにする。"""
    at = page.text.find(text)
    if at >= 0:
        page.text = page.text[:at] + USED + page.text[at + len(text) :]
    return at >= 0


def prefix_length(text: str, page: Page) -> int:
    """page にある、text のいちばん長い前半の長さ。"""
    low, high = 0, len(text)
    while low < high:
        middle = (low + high + 1) // 2
        if text[:middle] in page.text:
            low = middle
        else:
            high = middle - 1
    return low


def take(text: str, pages: list[Page]) -> bool:
    """text を pages から探し、見つかれば使用済みにする。ページをまたいでいてもよい。"""
    if any(use(page, text) for page in pages):
        return True
    # 出だしの数文字だけが別の段落に当たることがあるので、長く合うページから試す
    lengths = {i: prefix_length(text, page) for i, page in enumerate(pages[:-1])}
    order = sorted((i for i in lengths if lengths[i]), key=lambda i: -lengths[i])
    return any(take_across(text, pages[i:]) for i in order)


def take_across(text: str, pages: list[Page]) -> bool:
    """text の前半が pages の最初に、残りが後のページから続いてあるか。"""
    if use(pages[0], text):
        return True
    longest = prefix_length(text, pages[0])
    # 次のページの始まりと同じ文字がたまたま続くことがあるので、少しずつ短くして試す
    for length in range(longest, max(longest - 5, 0), -1):
        # あいだに図だけのページが入ることがあるので、その先も見る
        for i in range(1, min(len(pages), 4)):
            # 続きの出だしがあるページだけ先へ進む（総当たりになるのを防ぐ）
            if text[length : length + 8] in pages[i].text and take_across(text[length:], pages[i:]):
                return use(pages[0], text[:length])
    return False


def split_documents(names: list[str], titles: list[str], toc: list, count: int) -> dict[str, range]:
    """しおりから、各原稿のページの範囲を求める。しおりのない原稿は含めない。"""
    starts: dict[str, int] = {}
    at = 0
    for name, title in zip(names, titles, strict=True):
        for i in range(at, len(toc)):
            level, bookmark, page = toc[i][:3]
            bookmark = normalize(bookmark)
            # 「第1章」や「第I部」は、しおりと原稿の片方にしか付いていないことがある
            if level <= 2 and bookmark and (title.endswith(bookmark) or bookmark.endswith(title)):
                starts[name], at = page - 1, i + 1
                break
    ends = [*list(starts.values())[1:], count]
    return {name: range(start, end) for (name, start), end in zip(starts.items(), ends, strict=True)}


def check(pdf_path: Path, typst_dir: Path, doctree_dir: Path) -> tuple[list[str], str]:
    """(見つかった問題, 調べた量の説明) を返す。"""
    names = INCLUDE_RE.findall((typst_dir / "main.typ").read_text(encoding="utf-8"))
    doctrees = {n: pickle.loads((doctree_dir / f"{n}.doctree").read_bytes()) for n in names}
    with pymupdf.open(pdf_path) as pdf:
        pages = [read_page(page) for page in pdf]
        toc = pdf.get_toc()
    titles = [normalize(next(d.findall(nodes.title)).astext()) for d in doctrees.values()]
    ranges = split_documents(names, titles, toc, len(pages))

    problems = [f"p.{page.number}: {problem}" for page in pages for problem in page.problems]
    total = images = 0
    for name, doctree in doctrees.items():
        if name not in ranges:
            problems.append(f"{name}: しおりに見出しがありません")
            continue
        own = [pages[i] for i in ranges[name]]
        texts = expected_texts(doctree)
        total += len(texts)
        # 長いものから照合し、短い文字列が別の段落の一部に当たるのを防ぐ
        missing = {i for i in sorted(range(len(texts)), key=lambda i: -len(texts[i][0])) if not take(texts[i][0], own)}
        problems += [f"{name}: PDF に見当たりません: {texts[i][1][:60]}" for i in sorted(missing)]
        wanted, found = len(list(doctree.findall(nodes.image))), sum(page.images for page in own)
        images += wanted
        if wanted != found:
            problems.append(f"{name}: 図の数が違います（原稿 {wanted}、PDF {found}）")
    return problems, f"{len(pages)}ページ、本文{total}か所、図{images}点"
