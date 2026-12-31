"""PDF を作るときの Sphinx の設定。

translate/conf.py を読み込み、PDF に必要な設定だけを足す。
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# build.py --rev は、取り出した原稿の場所を PDF_SOURCE_DIR で渡す
SOURCE = Path(os.environ.get("PDF_SOURCE_DIR") or HERE.parents[1] / "translate")
exec(compile((SOURCE / "conf.py").read_text(encoding="utf-8"), SOURCE / "conf.py", "exec"))

sys.path.insert(0, str(HERE))
extensions = [*extensions, "typst_builder"]  # noqa: F821
# 付録 E と F の数式（$...$）を読む
myst_enable_extensions = [*myst_enable_extensions, "dollarmath"]  # noqa: F821

# 構成は下の typst_* で決めるので、index.rst は使わない
root_doc = "preface"
exclude_patterns = [*exclude_patterns, "index.rst"]  # noqa: F821
templates_path = []
html_static_path = []
# リンク先は typst_builder が章をまたいで確かめる
suppress_warnings = ["myst.xref_missing", "toc.not_included"]

# -- 本の構成 -----------------------------------------------------------------

typst_title = "Site Reliability Engineering"
typst_subtitle = "How Google Runs Production Systems"
typst_edition = "第2版"
typst_editors = [
    "Betsy Beyer", "Chris Jones", "Christof Leng",
    "David Huska", "Jennifer Petoff", "Niall Richard Murphy",
]

typst_front = ["praise", "dedication02", "foreword", "preface"]
# 各部に入る章は、parti.md などの toctree から読む
typst_parts = ["parti", "partii", "partiii", "partiv", "partv", "partvi"]
typst_appendices = ["appa", "appb", "appc", "appd", "appe", "appf", "appg"]
typst_back = ["colophon01", "colo"]
