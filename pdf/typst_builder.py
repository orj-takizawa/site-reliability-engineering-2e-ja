"""Sphinx の doctree を Typst に変換するビルダー。

``sphinx-build -b typst`` で使う。原稿（translate/*.md）は変更しない。
原稿固有の書き方のうち、次のものをここで解釈する。

- ``<a id="...">``           リンク先。直後の見出し・段落・図表に付ける
- ``**表1-1. 題**`` の段落   直後の表のキャプションにする
- 章題の直後の「〜 著」       執筆者の表示にする
- 引用の最後の段落           引用が2段落以上なら出典として扱う
- 表の先頭の空セル           上の行からの続きとして、罫線を引かない
"""

from __future__ import annotations

import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path

import budoux
from docutils import nodes
from sphinx import addnodes
from sphinx.builders import Builder
from sphinx.util import logging

logger = logging.getLogger(__name__)

# 和字とみなす文字（かな、漢字、和文の約物、全角形）
CJK = r"\u2e80-\u2fdf\u3000-\u30ff\u31f0-\u31ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef"
CJK_RE = re.compile(f"[{CJK}]")
LETTER_RE = re.compile(r"[\u3005-\u3007\u3041-\u30ff\u3400-\u9fff]")  # 約物を除いた和字
ANCHOR_RE = re.compile(r'<a\s+(?:id|name)="([^"]+)"\s*/?>')
TABLE_TITLE_RE = re.compile(r"^(表[0-9A-Z]+-[0-9]+)[.．]?\s*")
FIGURE_TITLE_RE = re.compile(r"^(図[0-9A-Z]+-[0-9]+)[.．]?\s*")
DOC_TITLE_RE = re.compile(r"^(第([0-9]+)章|付録([A-Z]))\s*")
BYLINE_RE = re.compile(r"(著|協力|寄稿|編)$")
LINK_RE = re.compile(r"^(?:%?([A-Za-z0-9_-]+)(?:\.html)?)?#(.+)$")
ROMAN = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

PHRASES = budoux.load_default_japanese_parser()

# 図の大きさの基準。解像度の情報がない PNG は、横 1400px 前後で本文幅になる
DEFAULT_DPI = 254


def quote(text: str) -> str:
    """Typst の文字列リテラルにする。"""
    text = text.replace("\\", "\\\\").replace('"', '\\"')
    text = text.replace("\n", "\\n").replace("\t", "\\t")
    return f'"{text}"'


def display_width(text: str) -> float:
    """全角を 1、半角を 0.5 とした文字列の幅。"""
    return sum(1 if CJK_RE.match(c) else 0.5 for c in text)


def png_width_pt(path: Path) -> float | None:
    """PNG の実寸の幅（pt）。解像度がなければ DEFAULT_DPI とみなす。"""
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width = int.from_bytes(data[16:20], "big")
    dpi = DEFAULT_DPI
    pos = data.find(b"pHYs", 0, data.find(b"IDAT"))
    if pos > 0 and data[pos + 12] == 1:
        dpi = int.from_bytes(data[pos + 4 : pos + 8], "big") * 0.0254
    return width / dpi * 72


def split_phrases(text: str) -> str:
    """見出しの文字列を文節に分け、文節の途中で改行しないようにする。"""
    phrases: list[str] = []
    for phrase in PHRASES.parse(text):
        # 和字と欧字の境目で分けると、あいだの空きが入らなくなる
        if phrases and bool(CJK_RE.match(phrases[-1][-1])) != bool(CJK_RE.match(phrase[0])):
            phrases[-1] += phrase
        else:
            phrases.append(phrase)
    out = []
    for phrase in phrases:
        boxed = 1 < len(phrase) and display_width(phrase) <= 14 and phrase == phrase.strip()
        if not boxed:
            out.append(f"#{quote(phrase)}")
            continue
        # 箱の終わりの「：」は行末とみなされて半角ぶん詰まり、次の字にかぶるので補う
        gap = "#h(0.5em, weak: true)" if phrase[-1] in "：；" else ""
        out.append(f"#box[#{quote(phrase)}]{gap}")
    return "".join(out)


class MathConverter:
    """TeX の数式を pandoc で Typst の数式にする。"""

    def __init__(self) -> None:
        self.cache: dict[tuple[str, bool], str] = {}

    def __call__(self, tex: str, display: bool) -> str:
        key = (tex.strip(), display)
        if key not in self.cache:
            source = f"\\[{key[0]}\\]" if display else f"\\({key[0]}\\)"
            result = subprocess.run(
                ["pandoc", "-f", "latex", "-t", "typst", "--wrap=none"],
                input=source, capture_output=True, text=True, check=True,
            )
            if result.stderr:
                logger.warning("数式を変換できません: %s\n%s", tex, result.stderr)
            self.cache[key] = result.stdout.strip()
        return self.cache[key]


class Writer:
    """1つの文書を Typst に変換する。"""

    def __init__(self, builder: TypstBuilder, docname: str, doctree: nodes.document) -> None:
        self.builder = builder
        self.docname = docname
        self.doctree = doctree
        self.footnotes = {
            id_: node for node in doctree.findall(nodes.footnote) for id_ in node["ids"]
        }
        self.used_footnotes: set[str] = set()
        self.pending: list[str] = []  # 次の要素に付けるリンク先
        self.texts: dict[int, str] = {}  # 空白を整えたテキスト
        self.gaps: dict[int, tuple[str, str]] = {}  # コードと数式の前後の空き
        self.in_heading = False
        self.nested = 0  # 囲みや箇条書きの中にいる深さ
        self.prefix = ""  # 節番号に付ける章番号
        self.counters = [0, 0]
        self.role = "chapter"

    # ---- リンク先 -------------------------------------------------------

    def label(self, anchor: str) -> str:
        return quote(f"{self.docname}#{anchor}")

    def take_anchors(self) -> str:
        anchors, self.pending = self.pending, []
        return "".join(f"#anchor({self.label(a)})" for a in anchors)

    def link_target(self, node: nodes.reference) -> tuple[str, str] | None:
        """本の中へのリンクなら (文書名, アンカー) を返す。"""
        if "refid" in node:
            return self.docname, node["refid"]
        uri = node.get("refuri", "")
        if re.match(r"^[a-z][a-z0-9+.-]*:", uri):
            return None
        match = LINK_RE.match(uri)
        return (match[1] or self.docname, match[2]) if match else ("", uri)

    # ---- 文書 -----------------------------------------------------------

    def document(self, role: str, number: str = "") -> str:
        """role は front / part / chapter / appendix / back のどれか。"""
        self.role = role
        sections = [n for n in self.doctree.children if isinstance(n, nodes.section)]
        if len(sections) != 1:
            logger.warning("%s: 見出し1が1つではありません", self.docname)
        out = []
        for node in self.doctree.children:
            if isinstance(node, nodes.section):
                out.append(self.doc_section(node, number))
            else:
                out.append(self.block(node))
        unused = set(self.footnotes) - self.used_footnotes
        if unused:
            logger.warning("%s: 参照されていない脚注があります: %s", self.docname, sorted(unused))
        return "\n\n".join(x for x in out if x) + "\n"

    def doc_section(self, section: nodes.section, number: str) -> str:
        title = section[0]
        plain = self.plain(title)
        match = DOC_TITLE_RE.match(plain)
        if match:
            number, self.prefix = match[1], match[2] or match[3]
            self.strip_prefix(title, match.end())
            plain = plain[match.end() :]
        elif self.role in ("chapter", "appendix"):
            logger.warning("%s: 見出し1に章番号がありません: %s", self.docname, plain)
        level = 2 if self.role in ("chapter", "appendix") else 1
        out = [self.heading(level, title, plain, number)]
        children = section.children[1:]
        first = next((c for c in children if isinstance(c, nodes.paragraph) and self.plain(c)), None)
        if first is not None and self.role == "chapter":
            lines = self.plain(first).splitlines()
            if lines and all(BYLINE_RE.search(line.strip()) for line in lines):
                children = [c for c in children if c is not first]
                body = self.inline_block(first)
                out.append(f"#byline[{body}]")
        out.append(self.blocks(children, depth=1))
        return "\n\n".join(x for x in out if x)

    def strip_prefix(self, title: nodes.title, length: int) -> None:
        text = next(title.findall(nodes.Text))
        text.parent.replace(text, nodes.Text(text.astext()[length:]))

    def heading(self, level: int, title: nodes.Element, plain: str, number: str) -> str:
        numbering = f"(..) => {quote(number)}" if number else "none"
        outlined = level <= 2 or (level <= 4 and self.role in ("chapter", "appendix"))
        anchors = self.take_anchors()
        self.in_heading = True
        body = self.inline_block(title)
        self.in_heading = False
        return (
            f"#heading(level: {level}, numbering: {numbering}, outlined: {str(outlined).lower()}, "
            f"supplement: [#{quote(plain)}])[{body}{anchors}]"
        )

    def section(self, node: nodes.section, depth: int) -> str:
        """depth は章の中での深さ（節が1、項が2）。"""
        title = node[0]
        number = ""
        if self.role in ("chapter", "appendix") and depth <= 2:
            self.counters[depth - 1] += 1
            if depth == 1:
                self.counters[1] = 0
            number = ".".join([self.prefix, *map(str, self.counters[:depth])])
        head = self.heading(depth + 2, title, self.plain(title), number)
        return head + "\n\n" + self.blocks(node.children[1:], depth + 1)

    # ---- ブロック -------------------------------------------------------

    def blocks(self, children: list[nodes.Node], depth: int = 0) -> str:
        out: list[str] = []
        visible = [c for c in children if not self.is_comment(c)]
        skip = False
        for i, node in enumerate(visible):
            if skip:
                skip = False
                continue
            following = visible[i + 1] if i + 1 < len(visible) else None
            if isinstance(node, nodes.section):
                out.append(self.section(node, depth))
            elif isinstance(following, nodes.table) and self.is_table_title(node):
                out.append(self.table(following, node))
                skip = True
            else:
                out.append(self.block(node))
        return "\n\n".join(x for x in out if x)

    def nest(self, children: list[nodes.Node]) -> str:
        self.nested += 1
        try:
            return self.blocks(children)
        finally:
            self.nested -= 1

    def block(self, node: nodes.Node) -> str:
        if self.is_comment(node) or isinstance(
            node, (nodes.transition, nodes.footnote, nodes.target, addnodes.toctree)
        ):
            return ""
        if isinstance(node, nodes.compound) and "toctree-wrapper" in node["classes"]:
            return ""
        method = getattr(self, f"block_{type(node).__name__}", None)
        if method is None:
            logger.warning("%s: 未対応の要素です: %s", self.docname, type(node).__name__)
            return ""
        return method(node)

    def block_paragraph(self, node: nodes.paragraph) -> str:
        if not self.plain(node) and not any(node.findall(nodes.image)):
            # リンク先だけの段落。次の要素に付ける
            for raw in node.findall(nodes.raw):
                self.pending += ANCHOR_RE.findall(raw.astext())
            return ""
        body = self.take_anchors() + self.inline_block(node)
        return body if CJK_RE.search(self.plain(node)) else f"#english[{body}]"

    def block_raw(self, node: nodes.raw) -> str:
        if node.get("format") == "html":
            anchors = ANCHOR_RE.findall(node.astext())
            self.pending += anchors
            if not anchors:
                logger.warning("%s: 未対応の HTML です: %s", self.docname, node.astext()[:80])
        return ""

    def block_bullet_list(self, node: nodes.bullet_list) -> str:
        return self.list_items("list", node)

    def block_enumerated_list(self, node: nodes.enumerated_list) -> str:
        start = node.get("start", 1)
        return self.list_items("enum", node, f"start: {start}, " if start != 1 else "")

    def list_items(self, func: str, node: nodes.Element, options: str = "") -> str:
        anchors = self.take_anchors()
        items = []
        for item in node.children:
            if isinstance(item, nodes.list_item):
                items.append(f"[{anchors}{self.nest(item.children)}]")
                anchors = ""
        return f"#{func}(tight: false, {options}\n  " + ",\n  ".join(items) + ",\n)"

    def block_definition_list(self, node: nodes.definition_list) -> str:
        out = []
        for item in node.children:
            if not isinstance(item, nodes.definition_list_item):
                continue
            anchors = self.take_anchors()
            terms = [f"[{self.inline_block(c)}]" for c in item.children if isinstance(c, nodes.term)]
            body = [self.nest(c.children) for c in item.children if isinstance(c, nodes.definition)]
            out.append(f"#definition([{anchors}], ({', '.join(terms)},))[{chr(10).join(body)}]")
        return "\n".join(out)

    def block_block_quote(self, node: nodes.block_quote) -> str:
        anchors = self.take_anchors()
        paragraphs = [c for c in node.children if not self.is_comment(c)]
        attribution = ""
        if len(paragraphs) > 1 and isinstance(paragraphs[-1], (nodes.paragraph, nodes.attribution)):
            source = paragraphs.pop()
            attribution = f"attribution: [{self.inline_block(source)}]"
        return f"#quotation({attribution})[{anchors}{self.nest(paragraphs)}]"

    def block_literal_block(self, node: nodes.literal_block) -> str:
        lang = node.get("language", "text")
        text = node.astext().rstrip("\n").expandtabs(4)
        return f"{self.take_anchors()}#raw(block: true, lang: {quote(lang)}, {quote(text)})"

    def block_math_block(self, node: nodes.math_block) -> str:
        return self.take_anchors() + self.builder.math(node.astext(), display=True)

    def block_admonition(self, node: nodes.admonition) -> str:
        anchors = self.take_anchors()
        title = self.inline_block(node[0]) if isinstance(node[0], nodes.title) else ""
        body = self.nest([c for c in node.children if not isinstance(c, nodes.title)])
        return f"#sidebar([{title}{anchors}])[\n{body}\n]"

    def notice(self, node: nodes.Element, kind: str) -> str:
        anchors = self.take_anchors()
        return f"#notice({quote(kind)})[\n{anchors}{self.nest(node.children)}\n]"

    def block_note(self, node: nodes.note) -> str:
        return self.notice(node, "NOTE")

    def block_tip(self, node: nodes.tip) -> str:
        return self.notice(node, "TIP")

    def block_warning(self, node: nodes.warning) -> str:
        return self.notice(node, "WARNING")

    def block_figure(self, node: nodes.figure) -> str:
        self.pending += node["ids"]
        image = next(node.findall(nodes.image))
        caption = next(node.findall(nodes.caption), None)
        number, title = self.split_title(caption, FIGURE_TITLE_RE) if caption else ("", "")
        return self.figure(image, number, title)

    def block_image(self, node: nodes.image) -> str:
        return self.figure(node, "", "")

    def figure(self, image: nodes.image, number: str, title: str) -> str:
        path = self.builder.use_image(image["uri"])
        width = png_width_pt(self.builder.srcdir / image["uri"])
        options = [f"no: {quote(number)}", f"alt: {quote(image.get('alt', ''))}"]
        if width:
            options.append(f"width: {width:.1f}pt")
        if self.nested:
            options.append("float: false")
        return f"#book-figure({quote(path)}, {', '.join(options)})[{title}{self.take_anchors()}]"

    # ---- 表 -------------------------------------------------------------

    def is_table_title(self, node: nodes.Node) -> bool:
        if not isinstance(node, nodes.paragraph) or not TABLE_TITLE_RE.match(self.plain(node)):
            return False
        inner = [c for c in node.children if not isinstance(c, nodes.raw) and c.astext().strip()]
        return len(inner) == 1 and isinstance(inner[0], nodes.strong)

    def split_title(self, node: nodes.Element, pattern: re.Pattern[str]) -> tuple[str, str]:
        """「図1-1. 題」を番号と題に分ける。"""
        plain = self.plain(node)
        match = pattern.match(plain)
        if not match:
            return "", self.inline_block(node)
        text = next(t for t in node.findall(nodes.Text) if t.astext().strip())
        body = text.astext().lstrip()
        text.parent.replace(text, nodes.Text(body[match.end() :]))
        return match[1], self.inline_block(node)

    def block_table(self, node: nodes.table) -> str:
        logger.warning("%s: キャプションのない表があります", self.docname)
        return self.table(node, None)

    def table(self, node: nodes.table, caption: nodes.paragraph | None) -> str:
        number = title = ""
        if caption is not None:
            for raw in caption.findall(nodes.raw):
                self.pending += ANCHOR_RE.findall(raw.astext())
            strong = next(caption.findall(nodes.strong))
            number, title = self.split_title(strong, TABLE_TITLE_RE)
        anchors = self.take_anchors()
        head = [row.children for t in node.findall(nodes.thead) for row in t.children]
        body = [row.children for t in node.findall(nodes.tbody) for row in t.children]
        columns = self.column_widths(head + body)
        self.nested += 1
        header = ", ".join(self.cell(c) for row in head for c in row)
        rows = []
        for i, row in enumerate(body):
            cells, leading = [], i > 0
            for cell in row:
                leading = leading and not self.plain(cell)
                cells.append("continued" if leading else self.cell(cell))
            rows.append("  " + ", ".join(cells) + ",")
        self.nested -= 1
        return (
            f"#book-table(no: {quote(number)}, title: [{title}{anchors}], columns: ({columns}),\n"
            f"  header: ({header},),\n" + "\n".join(rows) + "\n)"
        )

    def cell(self, node: nodes.entry) -> str:
        return f"[{self.blocks(node.children)}]"

    def column_widths(self, rows: list[list[nodes.entry]]) -> str:
        """中身の量に合わせた列幅。短い列は自動、長い列は残りの幅を分け合う。"""
        columns = list(zip(*[[display_width(self.plain(c)) for c in row] for row in rows], strict=True))
        available = 47 - 1.5 * len(columns)
        if sum(max(c) for c in columns) <= available:
            return ", ".join("auto" for _ in columns) + ","
        narrow = min(10.0, available / len(columns))
        out = []
        for column in columns:
            if max(column) <= narrow:
                out.append("auto")
            else:
                filled = [w for w in column if w]
                out.append(f"{(sum(filled) / len(filled) + max(filled)) ** 0.5:.2f}fr")
        return ", ".join(out) + ","

    # ---- インライン -----------------------------------------------------

    def is_comment(self, node: nodes.Node) -> bool:
        if isinstance(node, nodes.comment):
            return True
        return isinstance(node, nodes.raw) and node.astext().lstrip().startswith("<!--")

    def plain(self, node: nodes.Node) -> str:
        """脚注や HTML を除いた文字列。改行は br だけを残す。"""
        if isinstance(node, nodes.Text):
            return node.astext().replace("\n", " ")
        if isinstance(node, nodes.raw):
            return "\n" if node.astext().strip().startswith("<br") else ""
        if isinstance(node, nodes.footnote_reference):
            return ""
        return "".join(self.plain(c) for c in node.children).strip(" ")

    def normalize_spaces(self, block: nodes.Element) -> None:
        """Markdown の記法のために入っている空白を取り除く。

        リンクや強調や脚注の前後の空白と、行の折り返しは、和字に接していれば消す
        （和字と欧字のあいだの空きは Typst が入れる）。文中の空白は残す。
        「！」「？」のあとの空白は全角にする。
        """
        chars: list[tuple[str, int, int]] = []  # (文字, 持ち主, 位置)
        texts: dict[int, list[str]] = {}
        atoms: list[tuple[nodes.Element, int]] = []  # コードと数式。chars の中の位置を添える

        def collect(node: nodes.Node) -> None:
            if isinstance(node, nodes.Text):
                text = node.astext()
                texts[id(node)] = list(text)
                chars.extend((c, id(node), i) for i, c in enumerate(text))
            elif isinstance(node, (nodes.literal, nodes.math)):
                atoms.append((node, len(chars)))
                chars.append(("x", id(node), -1))
            elif isinstance(node, nodes.footnote_reference):
                chars.append(("", id(node), -1))
            elif isinstance(node, nodes.raw):
                if node.astext().strip().startswith("<br"):
                    chars.append(("\r", id(node), -1))
            else:
                for child in node.children:
                    collect(child)

        collect(block)
        i = 0
        while i < len(chars):
            if chars[i][0] not in (" ", "\n"):
                i += 1
                continue
            start = i
            while i < len(chars) and chars[i][0] in (" ", "\n", ""):
                i += 1
            run = [c for c in chars[start:i] if c[0]]
            before = next((c for c in reversed(chars[:start]) if c[0]), None)
            after = chars[i] if i < len(chars) else None
            touching = (
                len({c[1] for c in chars[max(0, start - 1) : i + 1]}) > 1
                or any(c[0] == "\n" for c in run)
            )
            if before is None or after is None or "\r" in (before[0], after[0]):
                space = ""
            elif before[0] in "！？" and CJK_RE.match(after[0]):
                space = "\u3000"
            elif touching and (CJK_RE.match(before[0]) or CJK_RE.match(after[0])):
                space = ""
            else:
                space = " "
            for n, (_, owner, pos) in enumerate(run):
                texts[owner][pos] = space if n == 0 else ""
        # 数式や、記号で始まるか終わるコードと、和字とのあいだには、Typst が空きを入れないので、
        # ここで入れる
        for node, i in atoms:
            code = node.astext() if isinstance(node, nodes.literal) else "$"
            before = next((c[0] for c in reversed(chars[:i]) if c[0].strip()), "")
            after = next((c[0] for c in chars[i + 1 :] if c[0].strip()), "")
            self.gaps[id(node)] = (
                "#thin-gap" if LETTER_RE.match(before) and not code[0].isalnum() else "",
                "#thin-gap" if LETTER_RE.match(after) and not code[-1].isalnum() else "",
            )
        self.texts.update({owner: "".join(text) for owner, text in texts.items()})

    def inline_block(self, node: nodes.Element) -> str:
        self.normalize_spaces(node)
        return self.inlines(node)

    def inlines(self, node: nodes.Element) -> str:
        return "".join(self.inline(c) for c in node.children)

    def inline(self, node: nodes.Node) -> str:
        if isinstance(node, nodes.Text):
            text = self.texts.get(id(node), node.astext())
            render = split_phrases if self.in_heading else lambda t: f"#{quote(t)}"
            parts = re.split("(\u3000)", text)
            return "".join("#zenkaku-space" if p == "\u3000" else render(p) for p in parts if p)
        if isinstance(node, nodes.raw):
            return self.inline_raw(node)
        if isinstance(node, nodes.strong):
            return f"#strong[{self.inlines(node)}]"
        if isinstance(node, nodes.emphasis):
            return f"#emph[{self.inlines(node)}]"
        if isinstance(node, nodes.literal):
            before, after = self.gaps.get(id(node), ("", ""))
            return f"{before}#raw({quote(node.astext())}){after}"
        if isinstance(node, nodes.math):
            before, after = self.gaps.get(id(node), ("", ""))
            return f"{before}#box[{self.builder.math(node.astext(), display=False)}]{after}"
        if isinstance(node, nodes.footnote_reference):
            return self.footnote(node)
        if isinstance(node, nodes.reference):
            return self.reference(node)
        if isinstance(node, (nodes.inline, nodes.paragraph)):
            return self.inlines(node)
        logger.warning("%s: 未対応の要素です: %s", self.docname, type(node).__name__)
        return ""

    def inline_raw(self, node: nodes.raw) -> str:
        if node.get("format") != "html" or self.is_comment(node):
            return ""
        html = node.astext().strip()
        anchors = ANCHOR_RE.findall(html)
        if anchors:
            return "".join(f"#anchor({self.label(a)})" for a in anchors)
        simple = {
            "</a>": "", "<br />": "#linebreak()", "<br>": "#linebreak()",
            "<sub>": "#sub[", "</sub>": "]", "<sup>": "#super[", "</sup>": "]",
        }
        if html not in simple:
            logger.warning("%s: 未対応の HTML です: %s", self.docname, html)
        return simple.get(html, "")

    def footnote(self, node: nodes.footnote_reference) -> str:
        refid = node["refid"]
        label = self.label(f"footnote-{refid}")
        if refid in self.used_footnotes:
            return f"#footnote(label({label}))"
        self.used_footnotes.add(refid)
        children = [c for c in self.footnotes[refid].children if not isinstance(c, nodes.label)]
        # 脚注の中では、段落の空白の調整がこの段落のものと混ざらない
        pending, self.pending = self.pending, []
        body = self.nest(children)
        self.pending = pending
        return f"#note({label})[{body}]"

    def reference(self, node: nodes.reference) -> str:
        body = self.inlines(node)
        target = self.link_target(node)
        if target is None:
            return f"#link({quote(node['refuri'])})[{body}]"
        resolved = self.builder.resolve(*target)
        if resolved is None:
            logger.warning("%s: リンク先がありません: %s（%s）", self.docname, "#".join(target), node.astext())
            return body
        docname, anchor = resolved
        if docname not in self.builder.included:
            return body  # 一部の章だけを組むときは、範囲の外へのリンクを張らない
        return f"#link(label({quote(f'{docname}#{anchor}')}))[{body}]"


class TypstBuilder(Builder):
    name = "typst"
    format = "typst"
    out_suffix = ".typ"
    supported_image_types = ["image/png", "image/jpeg", "image/svg+xml"]

    def get_outdated_docs(self) -> str:
        return "all documents"

    def get_target_uri(self, docname: str, typ: str | None = None) -> str:
        return f"%{docname}"

    def prepare_writing(self, docnames: set[str]) -> None:
        self.math = MathConverter()
        self.anchors: dict[str, set[str]] = {}
        self.owners: dict[str, list[str]] = {}
        self.included: set[str] = set()
        self.images: set[str] = set()

    # ---- 構成 -----------------------------------------------------------

    def outline(self) -> list[tuple[str, str, str]]:
        """本の構成を (役割, 文書名, 番号) の並びで返す。"""
        config = self.config
        out = [("front", d, "") for d in config.typst_front]
        for i, part in enumerate(config.typst_parts, 1):
            out.append(("part", part, f"第{ROMAN[i]}部"))
            out += [("chapter", d, "") for d in self.env.toctree_includes.get(part, [])]
        out += [("appendix", d, "") for d in config.typst_appendices]
        out += [("back", d, "") for d in config.typst_back]
        return out

    # ---- リンクと図 -----------------------------------------------------

    def collect_anchors(self, docname: str, doctree: nodes.document) -> None:
        anchors = {a for raw in doctree.findall(nodes.raw) for a in ANCHOR_RE.findall(raw.astext())
                   if not raw.astext().lstrip().startswith("<!--")}
        anchors |= {i for fig in doctree.findall(nodes.figure) for i in fig["ids"]}
        self.anchors[docname] = anchors
        for anchor in anchors:
            self.owners.setdefault(anchor, []).append(docname)

    def resolve(self, docname: str, anchor: str) -> tuple[str, str] | None:
        """リンク先を探す。文書名が合わなければ、アンカーの名前だけで探す。"""
        for name in (anchor, anchor.replace("_", "-")):
            if name in self.anchors.get(docname, ()):
                return docname, name
            owners = self.owners.get(name, [])
            if len(owners) == 1:
                return owners[0], name
        return None

    def use_image(self, uri: str) -> str:
        self.images.add(uri)
        return uri

    # ---- 出力 -----------------------------------------------------------

    def write_documents(self, _docnames: set[str]) -> None:
        outline = self.outline()
        listed = {d for _, d, _ in outline}
        missing = sorted(self.env.found_docs - listed)
        if missing:
            logger.warning("PDF の構成に入っていない原稿があります: %s", ", ".join(missing))

        doctrees = {d: self.env.get_and_resolve_doctree(d, self, tags=self.tags) for d in listed}
        for docname, doctree in doctrees.items():
            self.collect_anchors(docname, doctree)

        only = self.config.typst_only
        unknown = sorted(set(only) - listed)
        if unknown:
            logger.warning("指定された原稿がありません: %s", ", ".join(unknown))
        if only:
            outline = [entry for entry in outline if entry[1] in only]
        self.included = {d for _, d, _ in outline}
        for role, docname, number in outline:
            text = Writer(self, docname, doctrees[docname]).document(role, number)
            (self.outdir / f"{docname}.typ").write_text(
                '#import "book.typ": *\n\n' + text, encoding="utf-8"
            )
        (self.outdir / "main.typ").write_text(self.main(outline), encoding="utf-8")

    def main(self, outline: list[tuple[str, str, str]]) -> str:
        """各章を並べる main.typ を作る。"""
        config = self.config
        partial = bool(config.typst_only)
        info = {k: getattr(config, f"typst_{k}") for k in ("title", "subtitle", "edition", "editors")}
        lines = [
            '#import "book.typ": *',
            f"#show: book.with(title: {quote(' '.join(filter(None, [info['title'], info['edition']])))}, "
            f"authors: ({''.join(quote(e) + ', ' for e in info['editors'])}))",
        ]
        if not partial:
            lines.append(
                f"#title-page(title: {quote(info['title'])}, subtitle: {quote(info['subtitle'])}, "
                f"edition: {quote(info['edition'])}, "
                f"editors: ({''.join(quote(e) + ', ' for e in info['editors'])}))"
            )
        roles = Counter(role for role, _, _ in outline)
        started = set()
        for role, docname, _ in outline:
            zone = "front" if role == "front" else "main"
            if zone == "main" and "main" not in started:
                if not partial:
                    lines.append("#table-of-contents()")
                lines.append("#show: main-matter")
            started.add(zone)
            lines.append("#new-page()")
            if role == "appendix" and "appendix" not in started and roles["part"]:
                lines.append("#group-heading[付録]")
            started.add(role)
            lines.append(f'#include "{docname}.typ"')
        return "\n".join(lines) + "\n"

    def finish(self) -> None:
        for uri in sorted(self.images):
            target = self.outdir / uri
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(self.srcdir / uri, target)


def setup(app):
    app.add_builder(TypstBuilder)
    for name, default, kind in [
        ("title", "", str), ("subtitle", "", str), ("edition", "", str), ("editors", [], list),
        ("front", [], list), ("parts", [], list), ("appendices", [], list), ("back", [], list),
        ("only", [], list),
    ]:
        app.add_config_value(f"typst_{name}", default, "", types=[kind])
    return {"version": "1.0", "parallel_read_safe": True}
