// 日本語版 PDF のスタイル。
// typst_builder.py が出力する .typ から import して使う。

// ---- フォントと寸法 ---------------------------------------------------------

// 三点リーダーとダッシュは、欧文フォントではなく和文フォントの字形を使う
#let latin = regex("[^…‥―]")
#let serif = ((name: "Libertinus Serif", covers: latin), "Harano Aji Mincho")
#let sans = ((name: "Libertinus Sans", covers: latin), "Harano Aji Gothic")
// BIZTER の約物は字幅が狭く、Typst の約物の詰めと重なって隣の字にかぶるので使わない
#let display = ((name: "BIZTER", covers: regex("[^　-〟！（），．／：；？［］｛｝～…‥―・]")), "Harano Aji Gothic")
#let mono = ("PlemolJP Console HS",)

// 本文は 13Q（3.25mm）、1行43字
#let body-size = 9.21pt
#let small-size = 8.2pt
#let margin-inside = 22mm
#let margin-outside = 20.2mm
#let link-color = rgb("#1f4e79")
#let gray = luma(80)

#let no-indent = (amount: 0pt, all: true)

// ---- 小さな部品 -------------------------------------------------------------

#let anchor(name) = [#metadata(none)#label(name)]
#let zenkaku-space = h(1em, weak: true)
#let thin-gap = h(0.25em, weak: true)
#let english(body) = text(lang: "en", hyphenate: true, body)
// context に入れると、しおりの文字列に脚注の中身が混ざらない
#let note(name, body) = [#footnote(body)#label(name)]
#let new-page() = pagebreak(weak: true)
// 次の奇数ページへ進む。あいだに入る白紙には柱もノンブルも出さない
#let next-recto() = {
  set page(header: none)
  pagebreak(to: "odd", weak: true)
}

// 見出しの番号。見出しの numbering には決まった文字列を返す関数が入っている
#let number-of(it) = if it.numbering != none { numbering(it.numbering, 0) }

// 目次としおりで付録をまとめるための、紙面に出ない見出し
#let group-heading(body) = place(hide(
  heading(level: 1, numbering: none, supplement: body, outlined: true, bookmarked: true, text(size: 1pt, body)),
))

// 行数を変えずに幅をできるだけ狭め、最後の行だけが短くなるのを避ける
#let balanced(body) = layout(size => {
  let height(width) = measure(block(width: width, body)).height
  let (low, high) = (0pt, size.width)
  let target = height(high)
  while high - low > 2pt {
    let middle = (low + high) / 2
    if height(middle) > target or measure(body, width: middle).width > middle { low = middle } else { high = middle }
  }
  block(width: high, body)
})

// ---- 柱とノンブル -----------------------------------------------------------

#let running-title(it) = {
  let number = number-of(it)
  if number != none { [#number#h(1em)] }
  it.supplement
}

#let running-header() = context {
  let page-here = here().page()
  let openings = heading.where(level: 1).or(heading.where(level: 2))
  let on-page = query(openings).filter(h => h.location().page() == page-here)
  let folio = text(weight: "bold", counter(page).display())
  let odd = calc.odd(page-here)

  let title = none
  if on-page.len() == 0 {
    let before = query(selector(openings).before(here()))
    if before.len() == 0 { return }
    let chapter = before.last()
    title = running-title(chapter)
    if not odd {
      // 偶数ページには節を出す。このページで始まる節を優先する
      let sections = heading.where(level: 3, outlined: true)
      let next = query(selector(sections).after(here())).filter(h => h.location().page() == page-here)
      let previous = query(selector(sections).after(chapter.location()).before(here()))
      let section = if next.len() > 0 { next.first() } else if previous.len() > 0 { previous.last() }
      if section != none {
        title = running-title(section)
      }
    }
  }

  set text(font: sans, size: 8pt)
  set par(first-line-indent: no-indent)
  let bar = box(width: 1.2pt, height: 11pt, baseline: 2.5pt, fill: black)
  let gap = h(8pt)
  if title == none { bar = none }
  if odd { align(left)[#folio#gap#bar#gap#title] } else { align(right)[#title#gap#bar#gap#folio] }
  if title != none {
    v(-5pt)
    // 罫線はノドの側へ裁ち落とす
    let rule = line(length: 100% + margin-inside, stroke: 0.4pt)
    if odd { rule } else { move(dx: -margin-inside, rule) }
  }
}

// ---- 全体の設定 -------------------------------------------------------------

#let book(title: "", authors: (), body) = {
  set document(title: title, author: authors)
  set heading(bookmarked: true)
  set page(
    paper: "jis-b5",
    margin: (inside: margin-inside, outside: margin-outside, top: 23mm, bottom: 18mm),
    header: running-header(),
    header-ascent: 5mm,
    footer: none,
    numbering: "i",
  )
  // 行の高さを仮想ボディに揃え、書体が混ざっても行送りが変わらないようにする
  set text(font: serif, size: body-size, lang: "ja", region: "jp", top-edge: 0.88em, bottom-edge: -0.12em)
  set par(justify: true, leading: 0.72em, spacing: 0.72em, first-line-indent: (amount: 1em, all: true))

  show strong: set text(font: sans)
  // 和文には斜体がないので、ゴシック体にする
  show emph: set text(font: ((name: "Libertinus Serif", covers: latin), "Harano Aji Gothic"))
  show link: set text(fill: link-color)

  // ---- 見出し ----
  show heading: set text(font: display, weight: 800, hyphenate: false)
  show heading: set par(first-line-indent: no-indent, justify: false, leading: 0.5em)
  let opening(it) = {
    v(14mm)
    block(width: 100%, below: 16mm, sticky: true, align(right, {
      set text(size: 22pt)
      let number = number-of(it)
      if number != none { block(below: 0.6em, text(fill: gray, number)) }
      balanced(it.body)
    }))
    counter(footnote).update(0)
  }
  show heading.where(level: 1): opening
  show heading.where(level: 2): opening
  let hanging(size, above, below) = it => block(above: above, below: below, sticky: true, {
    set text(size: size)
    let number = number-of(it)
    if number == none { it.body } else {
      grid(columns: (auto, 1fr), column-gutter: 0.8em, number, it.body)
    }
  })
  show heading.where(level: 3): hanging(14pt, 2.2em, 1.1em)
  show heading.where(level: 4): hanging(11.5pt, 2em, 1em)
  show heading.where(level: 5): hanging(10pt, 1.8em, 0.9em)
  show heading.where(level: 6): hanging(9pt, 1.6em, 0.8em)

  // ---- 箇条書き ----
  // 記号を大きくしても行の高さは変えない
  let bullet = text(size: 1.35em, baseline: 0.06em, top-edge: "baseline", bottom-edge: "baseline")[•]
  set list(indent: 1em, body-indent: 0.5em, spacing: 0.9em, marker: (bullet, [–], bullet))
  set enum(indent: 1em, body-indent: 0.5em, spacing: 0.9em)
  show list: set block(above: 1.1em, below: 1.1em)
  show enum: set block(above: 1.1em, below: 1.1em)

  // ---- コード ----
  // raw の既定の 0.8 倍を打ち消し、本文より少しだけ小さくする
  show raw: set text(font: mono, size: 1em / 0.8 * 0.92, top-edge: 0.88em, bottom-edge: -0.12em)
  show raw.where(block: true): it => block(
    width: 100%, breakable: true, above: 1.3em, below: 1.3em,
    fill: luma(246), stroke: 0.4pt + luma(190), inset: 9pt, radius: 2pt,
    {
      set text(size: 7.4pt / 0.92 )
      set par(leading: 0.5em, justify: false, first-line-indent: no-indent)
      it
    },
  )

  // ---- 数式 ----
  show math.equation: set text(font: "Libertinus Math")
  show math.equation.where(block: true): set block(above: 1.3em, below: 1.3em)

  // ---- 脚注 ----
  set super(typographic: false, size: 0.68em, baseline: -0.38em)
  set footnote(numbering: n => [†#n])
  set footnote.entry(gap: 0.55em, indent: 0pt, separator: line(length: 25%, stroke: 0.4pt))
  show footnote.entry: it => {
    set text(size: 7.6pt)
    set par(leading: 0.55em, spacing: 0.55em, first-line-indent: no-indent)
    let at = it.note.location()
    grid(
      columns: (2.2em, 1fr),
      link(at, text(fill: black, numbering(it.note.numbering, ..counter(footnote).at(at)))), it.note.body,
    )
  }

  // ---- 図と表 ----
  show figure: set block(above: 1.8em, below: 1.8em)
  set place(clearance: 1.8em)

  body
}

// 本文の始まり。ページ番号を 1 に戻す
#let main-matter(body) = {
  next-recto()
  set page(numbering: "1")
  counter(page).update(1)
  body
}

// ---- ブロック ---------------------------------------------------------------

#let byline(body) = block(width: 100%, above: 0pt, below: 3em, align(right, {
  set text(font: sans, size: 8.6pt)
  set par(first-line-indent: no-indent, justify: false)
  body
}))

#let definition(anchors, terms, body) = {
  block(above: 1.2em, below: 0.75em, sticky: true, {
    set par(first-line-indent: no-indent)
    anchors
    text(font: sans, weight: "bold", terms.join(linebreak()))
  })
  block(above: 0.75em, below: 1.2em, inset: (left: 2em), {
    set par(first-line-indent: no-indent)
    body
  })
}

#let quotation(attribution: none, body) = block(
  width: 100%, above: 1.4em, below: 1.4em, inset: (left: 2em, right: 2em),
  {
    set par(first-line-indent: no-indent)
    // 出典の行だけが次のページに離れないようにする
    block(sticky: attribution != none, body)
    if attribution != none {
      block(above: 0.9em, width: 100%, align(right, {
        set text(size: small-size)
        set par(justify: false)
        [――#attribution]
      }))
    }
  },
)

#let boxed-text(body) = {
  set text(size: 8.6pt)
  body
}

// 囲み記事
#let sidebar(title, body) = block(
  width: 100%, breakable: true, above: 2em, below: 2em,
  fill: luma(244), stroke: (top: 1.2pt + gray, bottom: 0.4pt + gray), inset: (x: 13pt, y: 12pt),
  {
    block(below: 1.1em, sticky: true, {
      set par(first-line-indent: no-indent, justify: false)
      text(font: display, weight: 800, size: 11pt, title)
    })
    boxed-text(body)
  },
)

// NOTE、TIP、WARNING
#let notice(kind, body) = block(
  width: 100%, breakable: true, above: 1.7em, below: 1.7em,
  stroke: (left: 2.5pt + if kind == "WARNING" { black } else { luma(150) }),
  inset: (left: 12pt, right: 8pt, y: 5pt),
  {
    block(below: 0.8em, sticky: true, text(font: sans, weight: "bold", size: 7.6pt, tracking: 0.08em, kind))
    set par(first-line-indent: no-indent)
    boxed-text(body)
  },
)

// ---- 図と表 -----------------------------------------------------------------

#let caption-text(no, title) = {
  set text(font: sans, size: 8.2pt)
  set par(first-line-indent: no-indent, justify: false, leading: 0.55em)
  if no != "" { strong(no); h(1em) }
  title
}

#let book-figure(path, no: "", alt: "", width: 100%, float: true, title) = figure(
  placement: if float { auto } else { none },
  numbering: none,
  outlined: false,
  layout(size => {
    // 実寸を基準に、本文の幅と1ページの高さに収める
    let picture = image(path, width: if type(width) == length { calc.min(width, size.width) } else { width }, alt: alt)
    let measured = measure(picture, width: size.width)
    let limit = 175mm
    if measured.height > limit { picture = image(path, height: limit, alt: alt) }
    align(center, picture)
    v(0.9em, weak: true)
    align(center, block(width: auto, caption-text(no, title)))
  }),
)

// 上の行から続くセル。上の罫線を引かない
#let continued = table.cell(stroke: (top: none))[]

#let book-table(no: "", title: none, columns: (), header: (), ..cells) = {
  let line-stroke = 0.4pt + luma(140)
  let count = columns.len()
  let rows = calc.quo(cells.pos().len(), count)
  block(width: 100%, above: 1.8em, below: 1.8em, breakable: rows > 9, {
    set par(first-line-indent: no-indent, justify: false, leading: 0.5em, spacing: 0.5em)
    block(below: 0.8em, sticky: true, caption-text(no, title))
    set text(size: 8pt)
    show table.cell.where(y: 0): set text(font: sans, weight: "bold", fill: white)
    table(
      columns: columns,
      align: left + top,
      inset: (x: 6pt, y: 5pt),
      fill: (_, y) => if y == 0 { luma(70) },
      stroke: (x, y) => (
        top: if y > 0 { line-stroke },
        left: if x > 0 { line-stroke },
      ),
      table.header(..header),
      ..cells.pos(),
      // ページをまたいでも、表の下に罫線を引く
      table.footer(table.cell(colspan: count, inset: 0pt, stroke: (top: 0.8pt + gray, left: none))[]),
    )
  })
}

// ---- 扉と目次 ---------------------------------------------------------------

#let title-page(title: "", subtitle: "", edition: "", editors: ()) = page(header: none, {
  set par(first-line-indent: no-indent, justify: false)
  set align(center)
  v(1fr)
  text(font: display, weight: 800, size: 26pt, title)
  if subtitle != "" { block(above: 1.4em, text(font: sans, size: 12pt, fill: gray, subtitle)) }
  block(above: 3em, text(font: display, weight: 800, size: 16pt, edition))
  v(1fr)
  text(font: sans, size: 10pt, balanced[#editors.map(box).join[、]#h(1em)編])
  v(1.5fr)
  let revision = sys.inputs.at("revision", default: "")
  text(font: sans, size: 8pt, fill: gray, revision)
}) + next-recto()

#let table-of-contents() = {
  new-page()
  heading(level: 1, numbering: none, supplement: [目次], outlined: false, bookmarked: true)[目次]
  set par(first-line-indent: no-indent, justify: false, leading: 0.55em)
  show link: set text(fill: black)
  let entry(size, indent, above, font: serif, weight: "regular") = it => {
    let number = number-of(it.element)
    block(above: above, below: 0pt, inset: (left: indent), sticky: it.level < 3, {
      set text(font: font, size: size, weight: weight)
      link(it.element.location(), {
        if number != none { [#number#h(0.8em)] }
        it.element.supplement
        h(0.4em)
        box(width: 1fr, text(font: serif, size: 8pt, weight: "regular", repeat(gap: 2.5pt)[.]))
        h(0.4em)
        it.page()
      })
    })
  }
  show outline.entry.where(level: 1): entry(11pt, 0em, 1.9em, font: display, weight: 800)
  show outline.entry.where(level: 2): entry(10pt, 0em, 1.4em, font: display, weight: 800)
  show outline.entry.where(level: 3): entry(9pt, 1.5em, 0.75em)
  show outline.entry.where(level: 4): entry(8.4pt, 3.6em, 0.65em)
  outline(title: none, depth: 4)
}
