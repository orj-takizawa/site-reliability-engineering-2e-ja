#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["Sphinx==9.2.0", "myst-parser==5.2.1", "budoux==0.7.0", "PyMuPDF==2.3"]
# ///
"""日本語版の PDF を作る。

    tools/pdf/build.py                 # 本全体を tools/pdf/_build/sre2e-ja-<revision>.pdf に作る
    tools/pdf/build.py ch09 ch10       # 指定した原稿だけを作る（名前の最後に原稿名が付く）
    tools/pdf/build.py --rev <rev>     # 指定したコミット、タグ、ブランチの原稿で作る
    tools/pdf/build.py --check         # 作った PDF に、本文の抜けや崩れがないかも調べる
"""

import argparse
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from datetime import date
from pathlib import Path

import fonts

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
BUILD = HERE / "_build"
DOWNLOADED_FONTS = HERE / "_fonts"
FONTS = [
    "Harano Aji Mincho", "Harano Aji Gothic", "Libertinus Serif", "Libertinus Sans",
    "Libertinus Math", "BIZTER", "PlemolJP Console HS",
]


def git(*args: str) -> str:
    result = subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


def git_revision() -> str:
    commit = git("rev-parse", "--short", "HEAD") or "unknown"
    # 原稿が変更されていれば、コミットの内容と一致しないことを示す
    changed = "+" if git("status", "--porcelain", "--", "translate") else ""
    return commit + changed


def extract_manuscript(rev: str, directory: Path) -> str:
    """rev の translate/ を directory に取り出し、コミットの短縮形を返す。"""
    commit = git("rev-parse", "--verify", "--quiet", "--end-of-options", f"{rev}^{{commit}}")
    if not commit:
        sys.exit(f"リビジョンが見つかりません: {rev}")
    archive = subprocess.run(
        ["git", "-C", REPO, "archive", "--format=tar", commit, "translate"], capture_output=True,
    )
    if archive.returncode:
        sys.exit(f"{rev} から translate/ を取り出せません: {archive.stderr.decode().strip()}")
    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
        tar.extractall(directory, filter="data")
    if not (directory / "translate" / "conf.py").is_file():
        sys.exit(f"{rev} には translate/conf.py がないので、PDF を作れません")
    return git("rev-parse", "--short", commit)


def check_tools() -> None:
    missing = [tool for tool in ("typst", "pandoc") if not shutil.which(tool)]
    if missing:
        sys.exit(f"必要なコマンドがありません: {', '.join(missing)}")


def missing_fonts(directory: Path) -> list[str]:
    listed = subprocess.run(
        ["typst", "fonts", "--ignore-system-fonts", "--font-path", directory],
        capture_output=True, text=True, check=True,
    ).stdout.splitlines()
    return [font for font in FONTS if font not in listed]


def find_fonts(given: Path | None) -> Path:
    """フォントのディレクトリを決める。指定がなければ、配布元から取得したものを使う。"""
    if given:
        missing = missing_fonts(given)
        if missing:
            sys.exit(f"{given} に必要なフォントがありません: {', '.join(missing)}")
        return given
    fonts.ensure(DOWNLOADED_FONTS)
    return DOWNLOADED_FONTS


def main() -> None:
    parser = argparse.ArgumentParser(description="日本語版の PDF を作る")
    parser.add_argument("docs", nargs="*", metavar="原稿", help="作る原稿（例: ch09）。省略すると本全体")
    parser.add_argument("-o", "--output", type=Path, help="出力する PDF")
    parser.add_argument(
        "--font-dir", type=Path, default=os.environ.get("SRE_FONT_DIR") or None,
        help="フォントのディレクトリ。省略すると tools/pdf/_fonts を使い、なければ取得する",
    )
    parser.add_argument(
        "--rev", help="原稿を取り出すコミット、タグ、ブランチ。省略すると作業ツリーの原稿を使う",
    )
    parser.add_argument(
        "--check", action="store_true",
        help="作った PDF を原稿と照合し、本文の抜けや、版面からのはみ出しなどがあれば失敗にする",
    )
    args = parser.parse_args()
    if args.rev is None:
        build(args, REPO / "translate", BUILD / "doctrees", git_revision())
        return
    # 作業ツリーのキャッシュと混ざらないように、doctree も一時ディレクトリに置く
    with tempfile.TemporaryDirectory(prefix="sre2e-pdf-") as tmp:
        revision = extract_manuscript(args.rev, Path(tmp))
        build(args, Path(tmp) / "translate", Path(tmp) / "doctrees", revision)


def build(args: argparse.Namespace, source: Path, doctrees: Path, revision: str) -> None:
    docs = [Path(doc).stem for doc in args.docs]
    unknown = [doc for doc in docs if not (source / f"{doc}.md").is_file()]
    if unknown:
        sys.exit(f"translate/ に原稿がありません: {', '.join(unknown)}")
    check_tools()
    font_dir = find_fonts(args.font_dir)

    name = "-".join(["sre2e-ja", revision, *docs]) + ".pdf"
    output = (args.output or BUILD / name).resolve()
    typst_dir = BUILD / "typst"
    shutil.rmtree(typst_dir, ignore_errors=True)

    # tools/pdf/conf.py が、原稿と同じリビジョンの conf.py を読む
    os.environ["PDF_SOURCE_DIR"] = str(source)
    from sphinx.cmd.build import build_main

    status = build_main([
        "-q", "-b", "typst", "-c", str(HERE), "-d", str(doctrees),
        *(["-D", f"typst_only={','.join(docs)}"] if docs else []),
        str(source), str(typst_dir),
    ])
    if status:
        sys.exit(status)
    shutil.copyfile(HERE / "book.typ", typst_dir / "book.typ")

    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "typst", "compile", "--root", typst_dir,
        "--ignore-system-fonts", "--font-path", font_dir,
        "--input", f"revision={revision}（{date.today():%Y-%m-%d}）",
        typst_dir / "main.typ", output,
    ], check=True)
    print(output)
    if args.check:
        run_check(output, typst_dir, doctrees)


def run_check(output: Path, typst_dir: Path, doctrees: Path) -> None:
    from check import check

    problems, summary = check(output, typst_dir, doctrees)
    if problems:
        sys.exit("\n".join([*problems, f"検査: {len(problems)}件の問題があります（{summary}）"]))
    print(f"検査: 問題ありません（{summary}）")


if __name__ == "__main__":
    main()
