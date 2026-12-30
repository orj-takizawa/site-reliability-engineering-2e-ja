# PDF のビルド

`translate/` の原稿から、日本語版全体の PDF（JIS B5 判）を作ります。Sphinx が読み込んだ原稿を、`typst_builder.py` が [Typst](https://typst.app/) に変換して組みます。原稿と `translate/conf.py` は変更しません。

## 準備

- [uv](https://docs.astral.sh/uv/)、[Typst](https://github.com/typst/typst)、[Pandoc](https://pandoc.org/)（数式の変換に使います）

動作を確認したバージョンは、Typst 0.15.1 と Pandoc 3.11 です。Sphinx などの Python のパッケージは、`build.py` の実行時に uv が用意します。

フォントは、最初の実行時に公式の配布元から `pdf/_fonts/` に取得し（約44MB）、次からはそれを使います。別のディレクトリにあるものを使う場合は、`--font-dir` か環境変数 `SRE_FONT_DIR` で指定します。指定したディレクトリに足りないフォントがあれば止まります。

取得するフォントの版と SHA-256 は `fonts.py` で固定しています。どれも SIL Open Font License で公開されているものです。OS に入っているフォントは使いません。

| フォント | 用途 |
| --- | --- |
| Libertinus Serif、Harano Aji Mincho | 本文 |
| Libertinus Sans、Harano Aji Gothic | 強調、図表のキャプション、柱 |
| BIZTER | 見出し |
| PlemolJP Console HS | コード |
| Libertinus Math | 数式 |

## 使い方

```bash
pdf/build.py              # 本全体を pdf/_build/sre2e-ja-<revision>.pdf に作る（20秒前後）
pdf/build.py ch09 appf    # 指定した原稿だけを作る（数秒）
pdf/build.py -o out.pdf   # 出力先を変える
pdf/build.py --rev main   # 指定したリビジョンの原稿で作る
```

`<revision>` は Git のリビジョン（短縮形）です。扉の下にも、同じリビジョンが日付とともに入ります。コミットしていない変更が `translate/` にあると、`sre2e-ja-d967182+.pdf` のように後ろに `+` が付きます。

一部の原稿だけを作るときは、`sre2e-ja-<revision>-ch09-appf.pdf` のように原稿名が続きます。扉と目次を省き、範囲の外へのリンクを張りません。

`--rev` には、コミット、タグ、ブランチを指定します。`translate/` をそのリビジョンから一時ディレクトリに取り出して組むので、作業ツリーは変わらず、コミットしていない変更も入りません。スタイルや変換の処理は、作業ツリーの `pdf/` のものを使います。リモートの最新の原稿で作るときは、先に `git fetch` をしてください。

```bash
git fetch origin && pdf/build.py --rev origin/main
```

## ファイル

| ファイル | 内容 |
| --- | --- |
| `build.py` | フォントとコマンドを確かめ、Sphinx と Typst を実行する |
| `fonts.py` | フォントを配布元から取得する |
| `conf.py` | `translate/conf.py` に PDF 用の設定を足す。題名、前付け、部、付録、後付けの順序もここで決める |
| `typst_builder.py` | 原稿を Typst に変換する Sphinx のビルダー |
| `book.typ` | 判型、フォント、見出し、柱、図表などのスタイル |

## 原稿の書き方との対応

| 原稿 | PDF |
| --- | --- |
| `# 第1章 題`、`# 付録A 題` | 章番号と題に分ける。`##` と `###` には 1.1、1.1.1 のように番号を付ける |
| 章題の次の「〜 著」「〜 協力」 | 右寄せの執筆者名 |
| `**表1-1. 題**` の段落と、直後の表 | キャプション付きの表 |
| 先頭の列が空のセル | 上の行の続きとして、あいだに罫線を引かない |
| 2段落以上の引用 | 最後の段落を出典として右に寄せる |
| `::: {admonition} 題` | 囲み記事 |
| `:::{NOTE}`、`{TIP}`、`{WARNING}` | 左に線を引いた注記 |
| `<a id="...">` と `chNN.html#...` へのリンク | 本の中のリンク |
| `<!-- ... -->` | 出力しない |

原稿にリンク切れ、参照されない脚注、変換できない記法、構成に入っていないファイルがあると、ビルドのときに警告が出ます。
