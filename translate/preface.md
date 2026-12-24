<a id="preface"></a>
<!-- <<< -->
<!-- EN: == Preface -->
<!-- === -->
<!-- AI: == はじめに -->
<!-- === -->
# まえがき
<!-- >>> -->


<!-- <<< -->
<!-- EN: Ten years ago, the first edition of _Site Reliability Engineering_ set out to explain what Site Reliability Engineering (SRE) is and how Site Reliability Engineers (SREs) do it at Google. In the subsequent years, the role has become widespread beyond Google, and the approach we described has become broadly accepted in the industry. Meanwhile, the technology underpinning running large-scale distributed computing systems has become much more standardized and commoditized: unless you have very specific needs, you’re unlikely to build your own https://sre.google/sre-book/load-balancing-frontend[load balancer] or your own https://sre.google/sre-book/managing-critical-state[distributed consensus system with Paxos]—you’re probably either buying it as a service from a cloud provider or running an instance of open source software. -->
<!-- === -->
<!-- AI: 10年前、『_Site Reliability Engineering_』の第1版は、サイト信頼性エンジニアリング（SRE）とは何か、そしてGoogleにおいてサイト信頼性エンジニア（SRE）がどのようにそれを実践しているかを解説することを目的としていた。その後、この役割はGoogleの枠を超えて広く普及し、我々が説明したアプローチは業界で広く受け入れられるようになった。一方、大規模な分散コンピューティングシステムを運用するための基盤技術は、はるかに標準化・コモディティ化が進んだ。極めて特殊なニーズがない限り、独自のlink:https://sre.google/sre-book/load-balancing-frontend[ロードバランサや] https://sre.google/sre-book/managing-critical-state[Paxosを用いた]独自のlink:https://sre.google/sre-book/managing-critical-state[分散コンセンサスシステムを]構築することはまずないだろう。おそらく、クラウドプロバイダーからサービスとして購入するか、オープンソースソフトウェアのインスタンスを運用しているはずだ。 -->
<!-- === -->
10年前、初版の『SRE サイトリライアビリティエンジニアリング』は、サイトリライアビリティエンジニアリング（SRE）とは何か、そしてGoogleでサイトリライアビリティエンジニア（SRE）がそれをどのように行っているかを説明しようとしました。その後、この役割はGoogleの外にも広く普及し、私たちが説明したアプローチは業界で広く受け入れられるようになりました。一方で、大規模な分散コンピューティングシステムの運用を支える技術は、はるかに標準化され、コモディティ化しました。きわめて特殊なニーズがない限り、独自の [ロードバランサー](https://sre.google/sre-book/load-balancing-frontend) や、独自の [Paxosを用いた分散コンセンサスシステム](https://sre.google/sre-book/managing-critical-state) を構築することはまずないでしょう。おそらく、クラウドプロバイダーからサービスとして購入しているか、オープンソースソフトウェアのインスタンスを運用しているはずです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Furthermore, as we write this, AI is in the process of radically accelerating change in our field, as well as many others. We have no crystal ball to forecast what the future of running production environments will be like in another 10 years—or even, quite possibly, 10 _months_.footnote:[But see <<ch19>> for some thoughts!] -->
<!-- === -->
<!-- AI: さらに、この記事を執筆している現在、AIは私たちの分野をはじめ、多くの分野において変化を劇的に加速させつつある。私たちには、 10年後――あるいは、おそらく__10ヶ月後__――の本番環境の運用がどのようなものになるかを予測する水晶玉などない。footnote:[ただし、いくつかの考察については<<ch19,第19章を>>参照のこと！] -->
<!-- === -->
さらに、本書を執筆している今、AIは、私たちの分野をはじめ多くの分野で、変化を劇的に加速させつつあります。プロダクション環境の運用の未来が10年後、あるいは、ことによると「10ヶ月」後にどうなっているかを予測できる水晶玉を、私たちは持っていません。[^1]
<!-- >>> -->


<!-- <<< -->
<!-- EN: But what hasn’t changed? The fundamentals: SREs continue to be _engineers_, focusing on system _reliability_, for large-scale distributed computing _services_. -->
<!-- === -->
<!-- AI: しかし、変わっていないものは何か。それは基本だ。SREは依然として、大規模な分散__コンピューティングサービスの__ _システム信頼性に_ 焦点を当てる__エンジニア__である。 -->
<!-- === -->
しかし、変わっていないものは何でしょうか。それは基本です。SREは今も、大規模な分散コンピューティングの「サービス」を対象に、システムの「信頼性」に焦点を当てる「エンジニア」です。
<!-- >>> -->


<!-- <<< -->
<!-- EN: All of those trends, combined with what we know has stayed the same, have caused us to shift the focus of this edition toward the things we didn’t address in much detail the first time around—things that support well-functioning teams: the sociotechnical aspects of SRE. As a result, you’ll see more on understanding the value of what we do and how to provide that value and represent it within an organization—which was important 10 years ago but is even more important now. Something we also learned since the first edition is just how widespread this work—managing the whole lifecycle of software—is, and by how many different names it is called. We wrote in https://sre.google/books[_The Site Reliability Workbook_] about the relationship between https://sre.google/workbook/how-sre-relates[DevOps and SRE], but platform engineering has emerged since, and staff engineers often have that combination of deep expertise and holistic responsibility that is the hallmark of SRE. Regardless of what the role is called, though, we hope the material in the book will be of relevance to those who care about production. -->
<!-- === -->
<!-- AI: こうしたトレンドのすべてと、変わっていないとわかっている事柄とが相まって、今回の号では、前回あまり詳しく取り上げなかった点――つまり、円滑に機能するチームを支える要素、すなわちSREの社会技術的側面――に焦点を移すことになった。その結果、私たちの業務の価値を理解すること、その価値をどのように提供し、組織内でどのように表現するかについて、より多くの内容が盛り込まれている。これは 10年前も重要だったが、現在ではさらに重要になっている。また、初版以来私たちが学んだことの一つは、この業務――ソフトウェアのライフサイクル全体を管理すること――がいかに広範に及んでいるか、そしてどれほど多くの異なる名称で呼ばれているかということだ。私たちは https://sre.google/books[_『The Site 信頼性 Workbook』_] では、link:https://sre.google/workbook/how-sre-relates[DevOps とSREの関係]について触れたが、その後プラットフォームエンジニアリングという概念が登場し、スタッフエンジニアはしばしば、SREの特徴である深い専門知識と包括的な責任を兼ね備えている。しかし、その役割が何と呼ばれようと、本書の内容が本番環境に関連する人々にとって有益なものとなることを願っている。 -->
<!-- === -->
こうしたトレンドのすべてと、変わっていないと分かっていることとが合わさって、私たちは今回の版の焦点を、初版ではあまり詳しく扱わなかったこと、つまり、うまく機能するチームを支えるものである、SREの社会技術的な側面に移すことになりました。その結果、本書では、私たちの業務の価値を理解すること、そしてその価値をどのように提供し、組織の中でどのように示すかについて、より多くを扱っています。これは10年前も重要でしたが、今はさらに重要になっています。初版以来、私たちが学んだことがもう1つあります。それは、この業務（ソフトウェアのライフサイクル全体を管理すること）がいかに広く行われているか、そしてどれほど多くの異なる名称で呼ばれているかということです。私たちは [『The Site Reliability Workbook』](https://sre.google/books) で [DevOpsとSREの関係](https://sre.google/workbook/how-sre-relates) について書きましたが、その後、プラットフォームエンジニアリングが登場しました。また、スタッフエンジニアは、SREの特徴である、深い専門知識と包括的な責任の組み合わせを持っていることがよくあります。ただ、その役割が何と呼ばれていても、本書の内容が、プロダクション環境を重視する人たちにとって意味のあるものになることを願っています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: In the first edition, we used the metaphor of the work before and after the birth of a system being akin to labor and parenting. We believe this analogy still holds, especially in our current situation (see <<ch19>>), where birthing a system has gotten easier but it’s not yet clear that parenting or housework has. So much of software engineering is the question of what you can successfully ignore, and the fact that there _is_ a whole lifecycle cannot be ignored. -->
<!-- === -->
<!-- AI: 初版では、システムの誕生前後の作業を、出産や子育てに例える比喩を用いた。この比喩は今も有効だと考えている。特に現在の状況（<<ch19,第19章参照>>）においては、システムの「誕生」は容易になったが、「子育て」や「家事」が容易になったかどうかは、まだはっきりしないからだ。ソフトウェアエンジニアリングの多くは、「何を無視してよいのか」という質問であり、ライフサイクル全体__が存在するという__事実は無視できない。 -->
<!-- === -->
初版では、システムの誕生の前と後の作業を、出産と子育てにたとえる比喩を用いました。このたとえは今も通用すると考えています。システムを生み出すことは容易になったものの、子育てや家事も容易になったかどうかはまだはっきりしない現在の状況（[第19章](ch19.html#ch19) を参照）では、なおさらです。ソフトウェアエンジニアリングの多くは、何を無視してもうまくいくかという問いです。そして、ライフサイクル全体というものが「ある」という事実は、無視できません。
<!-- >>> -->


<!-- <<< -->
<!-- EN: However, another concept from the software engineering discourse has gained prominence in the decade since our first edition: technical debt. This is the term we use to capture the uneasy scenario we arrive at unintentionally when we have built the software on top of itself too much, and everything becomes difficult. Abstractions are stretched to their breaking point; pushing to production feels like trying to hammer a cube through a round hole, where the hammer occasionally bounces off and hits you in the knee. Eventually, you just want to stop and break apart the blocks of what you’ve built. -->
<!-- === -->
<!-- AI: しかし、初版からこの10年間で、ソフトウェアエンジニアリングの議論において、もう一つの概念が注目を集めるようになった。技術的負債だ。これは、ソフトウェアを自己積み重ねしすぎてしまい、意図せずして陥ってしまう不穏な状況を表現するために用いる用語であり、そこではすべてが困難になってしまう。抽象化は限界まで引き伸ばされ、本番環境へのデプロイは、まるで立方体を丸い穴にハンマーで押し込もうとするようなもので、ハンマーが時折跳ね返って自分の膝に当たってしまう。結局、すべてを止めて、構築したブロックを分割したくなるのだ。 -->
<!-- === -->
しかし、初版からの10年で、ソフトウェアエンジニアリングの議論から出てきた別の概念が注目を集めるようになりました。技術的負債です。これは、ソフトウェアの上にソフトウェアを積み重ねすぎて、あらゆることが困難になったときに、意図せずたどり着いてしまう不穏な状況を表すために用いる用語です。抽象化は限界まで引き伸ばされ、プロダクション環境へのプッシュは、立方体をハンマーで丸い穴に打ち込もうとするようなもので、ときどきハンマーが跳ね返って膝に当たります。最後には、ただ手を止めて、自分が作ったもののブロックをばらばらにしたくなります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We draw a comparison here to technical debt because, despite its ubiquity in software systems, it is often dismissed as only a source of developer sadness. But for those of us who care about production, technical debt is a leading indicator of something important: unreliability. -->
<!-- === -->
<!-- AI: ここで技術的負債との比較を行うのは、ソフトウェアシステムにおいて技術的負債が至る所に存在しているにもかかわらず、しばしば単なる開発者の悩みの種として片づけられてしまうからだ。しかし、本番環境を重視する私たちにとって、技術的負債は重要な事象、すなわち「信頼性の欠如」を示す先行指標となる。 -->
<!-- === -->
ここで技術的負債を引き合いに出すのは、技術的負債がソフトウェアシステムのいたるところにあるにもかかわらず、単なる開発者の悩みの種として片づけられることが多いからです。しかし、プロダクション環境を重視する私たちにとって、技術的負債は、重要なもの、つまり信頼性の低さの先行指標です。
<!-- >>> -->


<!-- <<< -->
<!-- EN: In the financial world, debt is not inherently bad. It is a leverage tool. You borrow capital to accelerate growth and invest in the future, accepting that you will pay it back with interest. In software, we do the same. We borrow from our future stability to ship a feature today, trading perhaps a robust architecture or the comprehensive testing that would have required more time and effort for speed to market. -->
<!-- === -->
<!-- AI: 金融の世界では、負債は本質的に悪いものではない。それはレバレッジの手段だ。成長を加速させ、将来に投資するために資本を借り入れ、利息を付けて返済することを受け入れる。ソフトウェアの世界でも、私たちは同じことをする。今日の機能リリースを実現するために将来の安定性を犠牲にし、市場投入までの時間を優先するために、堅牢なアーキテクチャや、より多くの時間と労力を要する包括的なテストを犠牲にすることもある。 -->
<!-- === -->
金融の世界では、負債は本質的に悪いものではありません。負債はレバレッジの手段です。成長を加速させ、将来に投資するために資本を借り入れ、利息を付けて返済することを受け入れます。ソフトウェアでも、私たちは同じことをしています。今日機能をリリースするために将来の安定性から借り入れ、より多くの時間と労力が必要だったはずの堅牢なアーキテクチャや包括的なテストを、市場投入までの速さと引き換えにすることもあります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: But software debt, like financial debt, always demands repayment, with interest. -->
<!-- === -->
<!-- AI: しかし、ソフトウェアの負債は、金融の負債と同様に、常に利息付きの返済を求められる。 -->
<!-- === -->
しかし、ソフトウェアの負債は、金融の負債と同じく、常に利息付きでの返済を求めます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: In production, that interest is paid in complexity, friction, and fragile systems. Every shortcut shrinks our margin for error. If we ignore the debt, the interest compounds silently. Eventually, if left unchecked, we face reliability bankruptcy. This isn’t just a slowdown in feature delivery; it is the outage that destroys user trust, or the codebase that’s so brittle that no one wants to work on it, much less deploy it. -->
<!-- === -->
<!-- AI: 本番環境において、その利息は複雑さ、摩擦、そして脆弱なシステムという形で支払われる。あらゆる近道は、許容エラーの幅を狭める。もしこの負債を無視すれば、利息は静かに膨れ上がる。最終的に、放置されれば信頼性の破綻に直面することになる。これは単に機能提供の遅延にとどまらない。ユーザの信頼を破壊するサービス停止や、誰も手をつけようとはせず、ましてやデプロイすることさえためらうほど脆弱なコードベースを招くのだ。 -->
<!-- === -->
プロダクション環境では、その利息は、複雑さ、摩擦、壊れやすいシステムという形で支払われます。近道をするたびに、ミスに対する余裕が小さくなります。負債を無視すれば、利息は静かに複利で膨らんでいきます。放置すれば、やがて信頼性の破綻に直面します。これは、単に機能の提供が遅くなるというだけのことではありません。ユーザーの信頼を壊すサービス障害であり、もろすぎて誰も手を入れたがらず、ましてやデプロイなどしたがらないコードベースです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: SRE is not a crusade for zero technical debt—a state that is both economically foolish and practically impossible for any system that is actually useful. Instead, SRE is the discipline of managing this risk portfolio. We are both engineers and production advisors, helping the organization decide when to borrow safely and when we must pay down the principal according to our agreed-upon risk ceilings, temporarily halting feature development to invest in repayment. -->
<!-- === -->
<!-- AI: SREは、技術的負債をゼロにするための聖戦ではない。そのような状態は、経済的にも愚かであり、実際に役立つシステムにとっては現実的に不可能なことだからだ。むしろ、SREとはこのリスクポートフォリオを管理する手法である。私たちはエンジニアであると同時に運用アドバイザーでもあり、組織がいつ安全に借入を行い、いつ合意されたリスク上限に従って元本を返済すべきかを判断できるよう支援し、返済に投資するために一時的に機能開発を停止させることもある。 -->
<!-- === -->
SREは、技術的負債をゼロにするための聖戦ではありません。技術的負債がゼロの状態は、実際に役に立つシステムにとっては、経済的に愚かであり、現実的にも不可能です。むしろ、SREはこのリスクのポートフォリオを管理する分野です。私たちはエンジニアであると同時にプロダクション環境のアドバイザーでもあり、いつなら安全に借り入れられるか、そしていつ、合意したリスクの上限に従って元本を返済しなければならないかを組織が判断するのを助け、返済に投資するために機能開発を一時的に停止することもあります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: This edition is about how we manage that balance. Many of the systems we run and the approaches we take have changed in the 10 years since the first edition, but this hasn’t: reliability is not a static state to be achieved and forgotten. It is an ongoing negotiation between complexity and business needs. The chapters that follow explore the tools, culture, and practices we use at Google to successfully navigate that complexity to provide reliable services. -->
<!-- === -->
<!-- AI: 本書では、そのバランスをいかに管理するかについて述べる。初版から10年の間に、私たちが運用するシステムの多くや採用するアプローチは変化したが、変わらないことがある。信頼性とは、一度達成すればそれで終わりという静的な状態ではない。それは、複雑さとビジネスニーズとの間の絶え間ない折り合いである。続く各章では、Googleで信頼性の高いサービスを提供するために、その複雑さをうまく乗り切るために私たちが用いているツール、文化、そして実践について探求する。 -->
<!-- === -->
今回の版は、そのバランスをどのように管理するかについてのものです。初版からの10年で、私たちが運用するシステムや取るアプローチの多くは変わりましたが、変わっていないこともあります。信頼性とは、一度達成したら忘れてよい静的な状態ではない、ということです。信頼性は、複雑さと事業のニーズのあいだの絶え間ない交渉です。以降の章では、その複雑さをうまく乗り切り、信頼性の高いサービスを提供するために、私たちがGoogleで用いているツール、文化、プラクティスを探っていきます。
<!-- >>> -->


<a id="preface_how_to_read_this_book"></a>
<!-- <<< -->
<!-- EN: .How to Read This Book -->
<!-- === -->
<!-- AI: .本書の読み取り方 -->
<!-- === -->
<!-- >>> -->


<!-- <<< -->
<!-- EN: **** -->
<!-- === -->
<!-- AI: **** -->
<!-- === -->
<!-- [囲みここから] -->
::: {admonition} 本書の読み方
<!-- >>> -->


<!-- <<< -->
<!-- EN: Like the first edition, this book is a series of essays written by members and alumni of Google’s Site Reliability Engineering organization. This time, we have expanded our view with authors from our Google partner teams who work with Google Cloud customers, and even to case studies from Disney, Etsy, Microsoft, and Spotify. It’s much more like conference proceedings than it is like a standard book by a single author or a small number of authors. Each chapter is intended to be read as part of a coherent whole, but a good deal can be gained by focusing on whatever subject particularly interests you. Where other chapters or sections support or inform the text, we reference them so you can explore accordingly. -->
<!-- === -->
<!-- AI: 初版と同様、本書はGoogleのサイト信頼性エンジニアリング（SRE）組織のメンバーやOB・OGによって書かれた一連のエッセイである。今回は、Google Cloudの顧客と協力するGoogleのパートナーチームの執筆者も加わり、さらにディズニー、Etsy、Microsoft、Spotifyの事例研究まで取り入れることで、視野を広げた。本書は、単一の著者や少数の著者による一般的な書籍というよりは、むしろカンファレンスの議事録に近い。各章は、一貫性のある全体の一部として読むことを想定しているが、特に興味のあるテーマに焦点を当てるだけでも多くの気づきが得られる。他の章やセクションが本文を補足・裏付けしている場合は、参照先を明記しているので、必要に応じて参照してほしい。 -->
<!-- === -->
初版と同じく、本書は、Googleのサイトリライアビリティエンジニアリング組織のメンバーやOB・OGが書いた一連のエッセイです。今回は、Google Cloudの顧客と協力しているGoogleのパートナーチームの著者を加え、さらにDisney、Etsy、Microsoft、Spotifyのケーススタディにまで視野を広げました。本書は、1人や少数の著者が書いた一般的な本というよりも、カンファレンスの論文集にずっと近いものです。各章は、まとまりのある全体の一部として読まれることを意図していますが、特に関心のあるテーマに絞って読むだけでも、得られるものはたくさんあります。ほかの章や節が本文を補ったり、本文の理解を助けたりする箇所では、それらを参照しているので、必要に応じてたどってください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: While the https://sre.google/books[first edition of this book] covered the foundational principles and practices of SRE, this edition delves into how these concepts and practices have developed and matured over the past decade. Additionally, we tackle some new topics: STPA and CAST (<<ch12>>), and how AI is changing the SRE profession (Chapters <<ch19>>, <<ch20>>, and <<ch22>>). We chose not to spend much time on topics that are evergreen and were well covered in the previous edition. As a result, you’ll see that the chapters don’t map one to one from the first edition to this one. It’s helpful to think of this work as a supplement to that book, rather than a wholesale replacement. -->
<!-- === -->
<!-- AI: https://sre.google/books[本書の第1版では] SREの基礎的な原則、プラクティスについて扱ったが、今版では過去10年間にわたり、これらの概念やプラクティスがどのように開発され、成熟してきたかを掘り下げている。さらに、STPAやCAST（<<ch12,第12章>>）、そしてAIがSREという職業にどのような変化をもたらしているか（<<ch19,第19章>>、<<ch20,第20章>>、<<ch22,第22章>>）といった新しいトピックにも取り組んでいる。私たちは、不変のテーマであり、前版で十分に網羅されていたトピックについては、あまり時間を割かないことにした。その結果、第1版と本書では、各章のマッピングが1対1ではないことがわかるだろう。本書を、前版を完全に置き換えるものではなく、その補足として捉えるのがよい。 -->
<!-- === -->
[本書の初版](https://sre.google/books) は、SREの基礎となる原則とプラクティスを扱いましたが、今回の版では、それらの概念とプラクティスがこの10年でどのように発展し、成熟してきたかを掘り下げます。さらに、STPAとCAST（[第12章](ch12.html#ch12)）や、AIがSREという職業をどのように変えつつあるか（[第19章](ch19.html#ch19)、[第20章](ch20.html#ch20)、[第22章](ch22.html#ch22)）といった、新しいトピックにも取り組んでいます。時代を問わず通用し、前の版で十分に扱ったトピックには、あまり時間を割かないことにしました。その結果、初版と今回の版とで、章が1対1に対応していないことが分かるでしょう。本書は、初版をまるごと置き換えるものではなく、初版を補うものと考えるとよいでしょう。
<!-- >>> -->
<!-- 作業者メモ :: AI が SRE を変えている話の章として <<ch19>>、<<ch20>>、<<ch22>> を挙げているが、第22章は SRE in Diverse Environments で、AI の章は第21章 How AI Supports SRE。<<ch22>> は <<ch21>> の誤りと思われる。参照は原文のままにした。 -->


<!-- <<< -->
<!-- EN: You don’t need to read the book in any particular order, though we’d suggest at least starting with Chapters <<ch01>>, <<ch02>>, and <<ch04>>. Reading cover to cover is, of course, also useful and possible. The chapters are grouped thematically into six parts: <<parti>>; <<partii>>; <<partiii>>; <<partiv>>; <<partv>>; and <<partvi>>. Each part has a small introduction that highlights what the individual chapters are about. -->
<!-- === -->
<!-- AI: 特定の順序で読み取る必要はないが、少なくとも <<ch01,第1章>>、<<ch02,第2章>>、<<ch04,第4章>>から始めることをお勧めする。もちろん、最初から最後まで通読することも有用であり、可能だ。各章はテーマ別に6つのパートに分類されている<<parti,。第I部「SREのコンテキスト」、>> <<partii,第II部「社会技術的基礎」>>；<<partiii,第III部「状況認識と継続的な準備態勢」>>；<<partiv,第IV部「インフラ設計」>>；<<partv,第V部「レジリエントな製品と創発的信頼性」>>；<<partvi,そして第VI部「展望」。>>各部には、その部の各章がどのような内容であるかを概説した短い導入部が付いている。 -->
<!-- === -->
本書は特定の順序で読む必要はありませんが、少なくとも [第1章](ch01.html#ch01)、[第2章](ch02.html#ch02)、[第4章](ch04.html#ch04) から読み始めることをお勧めします。もちろん、最初から最後まで通して読むことも有益ですし、そうすることもできます。各章は、テーマごとに6つの部にまとめられています。[第I部「SREを取り巻く状況」](part01.html#parti)、[第II部「社会技術的基盤」](part02.html#partii)、[第III部「状況認識と継続的備え」](part03.html#partiii)、[第IV部「インフラストラクチャの設計」](part04.html#partiv)、[第V部「弾力性のあるプロダクトと創発的信頼性」](part05.html#partv)、[第VI部「展望」](part06.html#partvi) です。各部には、それぞれの章が何について述べているかを紹介する短い導入があります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We hope this book will be at least as useful and interesting to you as putting it together was for us. -->
<!-- === -->
<!-- AI: 本書が、私たちにとっての編集作業と同じくらい、あるいはそれ以上に、読者の皆様にとって有益で興味深いものとなることを願っている。 -->
<!-- === -->
本書をまとめることが私たちにとってそうだったのと少なくとも同じくらい、本書があなたにとって有益で興味深いものになることを願っています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: — The Editors -->
<!-- === -->
<!-- AI: — 編集者一同 -->
<!-- === -->
編者一同
<!-- >>> -->


<!-- <<< -->
<!-- EN: **** -->
<!-- === -->
<!-- AI: **** -->
<!-- === -->
<!-- [囲みここまで] -->
:::
<!-- >>> -->


<a id="preface_guidance_for_specific_groups_of_readers"></a>
<!-- <<< -->
<!-- EN: === Guidance for Specific Groups of Readers -->
<!-- === -->
<!-- AI: === 特定の読者層に向けた指針 -->
<!-- === -->
## 特定の読者層に向けた指針
<!-- >>> -->


<!-- <<< -->
<!-- EN: As we approached this book, it was helpful for us to think of broad categories of readers to address. We identified the following three groups to guide our writing: -->
<!-- === -->
<!-- AI: 本書の執筆にあたって、対象とする読者の大まかなカテゴリーを考えることは有益だった。執筆の指針として、以下の3つのグループを特定した： -->
<!-- === -->
本書に取り組むにあたっては、対象とする読者の大まかなカテゴリーを考えることが役に立ちました。執筆の指針として、次の3つのグループを特定しました。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Aspiring SREs:: Individuals who are new to core SRE concepts, such as recent graduates or those transitioning into SRE from another discipline -->
<!-- EN: Practitioners:: Seasoned technical engineers who are actively working hands-on in the SRE space -->
<!-- EN: Leaders:: Executives, managers, and C-suite individuals who need to understand the strategic, organizational, and business value of SRE -->
<!-- === -->
<!-- AI: SRE志望者たち:: SREの主要な概念に不慣れな個人、例えば新卒者や、他の分野からSREへ移行しようとしている人々 -->
<!-- AI: 実務者:: SREの分野で積極的に実務に携わっている経験豊富な技術エンジニア -->
<!-- AI: リーダー:: SREの戦略的、組織的、およびビジネス上の価値を理解する必要がある経営幹部、マネージャー、およびCスイートの担当者 -->
<!-- === -->
SREを目指す方

:   新卒者や、ほかの分野からSREに移ろうとしている人など、SREの中核となる概念に初めて触れる方

実践者

:   SREの分野で、実際に手を動かして活躍している、経験豊富なエンジニア

リーダー

:   SREが戦略、組織、事業の面で持つ価値を理解する必要がある、経営幹部、マネージャー、CxOの立場にある人
<!-- >>> -->


<!-- <<< -->
<!-- EN: While no grouping or reading guide is perfect or perfectly comprehensive, here are some groupings of content you might find particularly helpful based upon which of these categories you fall into. -->
<!-- === -->
<!-- AI: どのような分類や読み取りガイドも完璧であるとは限らず、また完全に網羅的であるわけでもないが、読者がどのカテゴリーに属するかによって、特に役立つと思われるコンテンツの分類を以下に示す。 -->
<!-- === -->
どのような分類や読み方のガイドも、完璧ではなく、完全に網羅的でもありませんが、ここでは、あなたがこれらのカテゴリーのどれに当てはまるかに応じて、特に役立ちそうな内容のまとまりを紹介します。
<!-- >>> -->


<a id="preface_the_aspiring_sre_context_and_overviews"></a>
<!-- <<< -->
<!-- EN: ==== Aspiring SREs: Context and Overviews -->
<!-- === -->
<!-- AI: ==== SREを目指す方：コンテキストと概要 -->
<!-- === -->
### SREを目指す方：コンテキストと概要
<!-- >>> -->


<!-- <<< -->
<!-- EN: We recommend the following resources for aspiring SREs: -->
<!-- === -->
<!-- AI: SREを目指す方には、以下のリソースをお勧めする： -->
<!-- === -->
SREを目指す方には、次の資料をお勧めします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: The https://sre.google/books[first edition of this book]:: Covers the foundational principles and practices of SRE. -->
<!-- EN: The <<foreword>>:: Sets the historical stage for this book, reflecting on the last decade of SRE and introducing overarching concepts like "reliability by default." -->
<!-- EN: Introductions to each of the six parts:: Help orient newcomers to the themes, definitions, and upcoming technical concepts of each major section of the book. -->
<!-- EN: <<ch01>>:: Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book. -->
<!-- EN: <<ch03>>:: Explains how modern production ecosystems have evolved, in addition to the broad industry shifts (CapEx to OpEx, virtual machines to containers, FinOps) that establish the parameters of modern production. -->
<!-- EN: <<ch10>>:: Discusses setting up on-call rotations, establishing incident response teams (IRTs), and mitigating live outages. -->
<!-- EN: https://goo.gle/enterprise-roadmap-to-sre[Enterprise Roadmap to SRE]:: Provides a step-by-step approach for integrating the SRE function into an organization. -->
<!-- === -->
<!-- AI: https://sre.google/books[本書の初版]:: SREの基礎となる原則、プラクティスについて解説する。 -->
<!-- AI: <<foreword,序文>>:: 本書の背景となる歴史的経緯を解説し、過去10年間のSREの歩みを振り返るとともに、「デフォルトでの信頼性」といった包括的な概念を紹介する。 -->
<!-- AI: 6つのパートごとの導入部:: 本書の各主要セクションで取り上げられるテーマ、定義、および今後登場する技術の概念について、初心者が理解を深められるよう手助けする。 -->
<!-- AI: <<ch01,第1章「導入部：私たちの活動とその理由のモデル化」>>:: 本書で取り上げられるSREの概念の全体像を読者が把握できるよう、構造的なロードマップとして機能する。 -->
<!-- AI: <<ch03,第3章「生産の動向」>>:: 現代の運用環境のパラメータを確立する広範な業界の変化（CapExからOpExへ、仮想マシンからコンテナへ、FinOps）に加え、現代の運用エコシステムがどのように進化してきたかを解説する。 -->
<!-- AI: <<ch10,第10章「インシデント管理とオンコール」>>:: オンコールローテーションの設定、インシデント対応チーム（IRT）の構築、および稼働中のサービス停止の緩和について論じる。 -->
<!-- AI: https://goo.gle/enterprise-roadmap-to-sre[SREに向けたエンタープライズ・ロードマップ]:: SRE 機能を組織に統合するための段階的なアプローチを提供する。 -->
<!-- === -->
[本書の初版](https://sre.google/books)

:   SREの基礎となる原則とプラクティスを扱っています。

[「序文」](foreword01.html#foreword)

:   本書の歴史的な背景を示します。SREのこの10年を振り返り、「最初から備わる信頼性」（reliability by default）のような、全体を貫く概念を紹介します。

6つの部それぞれの導入

:   本書の大きな区切りである各部のテーマ、定義、その部で出てくる技術的な概念を、SREに初めて触れる方がつかめるようにします。

[第1章「導入：私たちの活動とその理由のモデル化」](ch01.html#ch01)

:   本書で扱うSREの概念の全体像を読者がつかめるように、構造的なロードマップの役割を果たします。

[第3章「プロダクション環境のトレンド」](ch03.html#ch03)

:   現代のプロダクション環境のエコシステムがどのように進化してきたかを説明します。あわせて、現代のプロダクション環境の前提を形づくる業界の大きな変化（CapExからOpExへ、仮想マシンからコンテナへ、FinOps）も説明します。

[第10章「インシデント管理とオンコール」](ch10.html#ch10)

:   オンコールローテーションの組み方、インシデント対応チーム（IRT）の立ち上げ、進行中のサービス障害の緩和について述べます。

[『Enterprise Roadmap to SRE』](https://goo.gle/enterprise-roadmap-to-sre)

:   SREの職能を組織に取り入れるための、段階を追ったアプローチを示します。
<!-- >>> -->


<a id="preface_the_practitioner_technical_implementation_and_operations"></a>
<!-- <<< -->
<!-- EN: ==== Practitioners: Technical Implementation and Operations -->
<!-- === -->
<!-- AI: ==== 実務者向け：技術的な実装と運用 -->
<!-- === -->
### 実践者向け：技術的な実装と運用
<!-- >>> -->


<!-- <<< -->
<!-- EN: We recommend the following resources for practitioners: -->
<!-- === -->
<!-- AI: 実務者には、以下のリソースをお勧めする： -->
<!-- === -->
実践者には、次の資料をお勧めします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: <<ch01>>:: Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book. -->
<!-- EN: <<ch08>>:: Provides practical advice for defining service level indicators (SLIs), setting error budgets, writing alerting rules, and implementing client-side/per-customer monitoring. -->
<!-- EN: <<ch09>>:: Provides architectural guidance for building observability platforms, using OpenTelemetry, and instrumenting client-side telemetry. -->
<!-- EN: <<ch10>>:: Discusses setting up on-call rotations, establishing IRTs, and mitigating live outages. -->
<!-- EN: <<ch11>>:: Outlines the hands-on process of conducting blameless postmortems, layered reviews, and integrating systems thinking into daily operations. -->
<!-- EN: <<ch12>>:: Takes a deep dive into applying the STAMP, STPA, and CAST frameworks for proactive hazard analysis and complex root-causing. -->
<!-- EN: <<ch13>>:: Provides tactical frameworks for when and how to write automation, evaluating technical debt, and avoiding the "ironies of automation." -->
<!-- EN: <<ch14>>:: Provides a roadmap for transforming testing from a mere pre-deployment gate into a proactive operational strategy, leveraging advanced techniques like testing in production, fault injection, and formal methods. -->
<!-- EN: <<ch15>>:: Offers technical guidance on load shedding, managing failure domains, resource pooling, and the mathematics of capacity efficiency. -->
<!-- EN: <<ch16>>:: Details specific strategies for data replication, differential versus incremental backups, checksumming, and restoring corrupted data. -->
<!-- EN: <<ch17>>:: Provides a technical view on implementing architectural failure domains, graceful degradation, adaptive throttling, and fallback mechanisms. -->
<!-- EN: <<ch18>>:: Outlines how platform engineering in SRE can reduce cognitive load and improve reliability by shifting infrastructure complexity into "golden paths," standardized policies, and curated self-service solutions. -->
<!-- EN: <<ch20>>:: Focuses on the technical challenges of managing ML/AI workloads, such as TPU capacity planning, ML goodput, and building model qualification pipelines. -->
<!-- EN: <<ch21>>:: Provides a framework for transitioning from deterministic automation to probabilistic "SRE AI," while ensuring autonomous agents safely manage large-scale system complexity. -->
<!-- EN: <<ch22>>:: Offers pragmatic guides for solo SREs at startups and engineers navigating constrained, legacy, or heavily regulated environments. -->
<!-- === -->
<!-- AI: <<ch01,第1章「導入部：私たちの活動とその理由をモデル化する」>>:: 本書で取り上げられるSREの概念の全体像を読者が把握できるよう、構造的なロードマップとして機能する。 -->
<!-- AI: <<ch08,第8章「サービスレベル目標」>>:: サービスレベル指標（SLI）の定義、エラーバジェットの設定、アラートルールの作成、およびクライアント側／顧客ごとの監視の実装に関する実践的なアドバイスを提供する。 -->
<!-- AI: <<ch09,第9章「可観測性と監視」>>:: 可観測性プラットフォームの構築、 OpenTelemetryの活用、およびクライアントサイドのテレメトリの計測に関するアーキテクチャ上の指針を提供する。 -->
<!-- AI: <<ch10,第10章「インシデント管理とオンコール体制」>>:: オンコールローテーションの設定、IRTの構築、および稼働中の障害の緩和について論じる。 -->
<!-- AI: <<ch11,第11章「インシデントからの学び」>>:: 「非非難型」の事後分析、階層的なレビューの実施、およびシステム思考を日常業務に統合するための実践的なプロセスを概説する。 -->
<!-- AI: <<ch12,第12章「STPAとCASTを用いたSREのための安全工学」>>:: STAMP、 STPA、およびCASTフレームワークを適用し、予防的なリスク分析や複雑な根本原因の特定を行う方法を深く掘り下げる。 -->
<!-- AI: <<ch13,第13章「自動化とツール」>>:: 自動化をいつ、どのように実装するか、技術的負債の評価、そして「自動化の皮肉」を回避するための戦術的フレームワークを提供する。 -->
<!-- AI: <<ch14,第14章「テスト」>>:: テストを単なるデプロイ前のゲートから、プロアクティブな運用戦略へと変革するためのロードマップを提示する。これには、本番環境でのテスト、フォールトインジェクション、形式手法といった高度なテクニックの活用が含まれる。 -->
<!-- AI: <<ch15,第15章「キャパシティプランニング」>>:: 負荷制限、障害ドメインの管理、リソースプーリング、およびキャパシティ効率性の数学的側面に関する技術的なガイダンスを提供する。 -->
<!-- AI: <<ch16,第16章「データ管理」>>:: データレプリケーション、差分バックアップと増分バックアップの比較、チェックサム計算、および破損データの復元に関する具体的な戦略を詳述する。 -->
<!-- AI: <<ch17,第17章「レジリエンスを考慮した設計」>>:: アーキテクチャ上の失敗ドメイン、グレースフル・デグラデーション、適応型スロットリング、およびフォールバックメカニズムの実装に関する技術的な見解を提供する。 -->
<!-- AI: <<ch18,第18章「SREにおけるプラットフォームエンジニアリング」>>:: SREにおけるプラットフォームエンジニアリングが、インフラの複雑さを「ゴールデンパス」、標準化されたポリシー、厳選されたセルフサービス解決策へと移行させることで、認知的負荷を軽減し、信頼性を向上させる方法を概説する。 -->
<!-- AI: <<ch20,第20章「SREがAIをどのように支援するか」>>:: TPUのキャパシティプランニング、MLのグッドプット、モデル認定パイプラインの構築など、ML/AI ワークロードの管理における技術的課題に焦点を当てる。 -->
<!-- AI: <<ch21,第21章「AIがSREをどのように支えるか」>>:: 自律型エージェントが大規模なシステムの複雑さを安全に管理できるようにしつつ、決定論的自動化から確率論的な「SRE AI」へと移行するためのフレームワークを提供する。 -->
<!-- AI: <<ch22,第22章「多様な環境におけるSRE」>>:: スタートアップで単独で活動するSREや、制約の多い環境、レガシー環境、あるいは厳格な規制下にある環境で業務を行うエンジニアに向けた、実践的なガイドを提供する。 -->
<!-- === -->
[第1章「導入：私たちの活動とその理由のモデル化」](ch01.html#ch01)

:   本書で扱うSREの概念の全体像を読者がつかめるように、構造的なロードマップの役割を果たします。

[第8章「サービスレベル目標」](ch08.html#ch08)

:   サービスレベル指標（SLI）の定義、エラーバジェットの設定、アラートのルールの書き方、クライアント側や顧客ごとのモニタリングの実装について、実践的な助言を示します。

[第9章「オブザーバビリティとモニタリング」](ch09.html#ch09)

:   オブザーバビリティのプラットフォームの構築、OpenTelemetryの使用、クライアント側のテレメトリーの計装について、アーキテクチャの指針を示します。

[第10章「インシデント管理とオンコール」](ch10.html#ch10)

:   オンコールローテーションの組み方、IRTの立ち上げ、進行中のサービス障害の緩和について述べます。

[第11章「インシデントからの学び」](ch11.html#ch11)

:   非難のないポストモーテムの実施、多層的なレビュー、日々の運用へのシステム思考の取り入れについて、実践的なプロセスを概説します。

[第12章「STPAとCASTによるSREのための安全工学」](ch12.html#ch12)

:   プロアクティブなハザード分析と、複雑な原因の究明のために、STAMP、STPA、CASTのフレームワークを適用する方法を深く掘り下げます。

[第13章「自動化とツール群」](ch13.html#ch13)

:   自動化をいつ、どのように書くか、技術的負債をどう評価するか、「自動化の皮肉」をどう避けるかについて、戦術的なフレームワークを示します。

[第14章「テスト」](ch14.html#ch14)

:   プロダクション環境でのテスト、フォールトインジェクション、形式手法といった高度な手法を活用して、テストを単なるデプロイ前の関門から、プロアクティブな運用の戦略へと変えるためのロードマップを示します。

[第15章「キャパシティプランニング」](ch15.html#ch15)

:   ロードシェディング、障害ドメインの管理、リソースプーリング、キャパシティの効率の数学について、技術的な指針を示します。

[第16章「データ管理」](ch16.html#ch16)

:   データレプリケーション、差分バックアップと増分バックアップの比較、チェックサム、破損したデータのリストアについて、具体的な戦略を詳しく説明します。

[第17章「弾力性を考慮した設計」](ch17.html#ch17)

:   アーキテクチャ上の障害ドメイン、グレースフルデグラデーション、適応型スロットリング、フォールバックの仕組みの実装について、技術的な見方を示します。

[第18章「SREにおけるプラットフォームエンジニアリング」](ch18.html#ch18)

:   SREにおけるプラットフォームエンジニアリングが、インフラストラクチャの複雑さを「ゴールデンパス」、標準化されたポリシー、厳選されたセルフサービスの解決策に移すことで、認知負荷を減らし、信頼性を高める方法を概説します。

[第20章「SREによるAIの支援」](ch20.html#ch20)

:   TPUのキャパシティプランニング、MLのグッドプット、モデルの適格性評価のパイプラインの構築など、ML/AIのワークロードを管理する上での技術的な課題に焦点を当てます。

[第21章「AIによるSREの支援」](ch21.html#ch21)

:   自律的なエージェントが大規模なシステムの複雑さを安全に扱えるようにしながら、決定論的な自動化から確率的な「SRE AI」へと移行するためのフレームワークを示します。

[第22章「多様な環境におけるSRE」](ch22.html#ch22)

:   スタートアップのソロSREや、制約の多い環境、レガシーな環境、規制の厳しい環境で働くエンジニアに向けて、実践的な手引きを示します。
<!-- >>> -->


<a id="preface_the_leader_strategy_culture_and_organization"></a>
<!-- <<< -->
<!-- EN: ==== Leaders: Strategy, Culture, and Organization -->
<!-- === -->
<!-- AI: ==== リーダー向け：戦略、文化、組織 -->
<!-- === -->
### リーダー向け：戦略・文化・組織
<!-- >>> -->


<!-- <<< -->
<!-- EN: We recommend the following resources for leaders: -->
<!-- === -->
<!-- AI: リーダーには、以下のリソースをお勧めする： -->
<!-- === -->
リーダーには、次の資料をお勧めします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: <<ch01>>:: Serves as a structural roadmap to orient the reader to the landscape of SRE concepts covered in this book. -->
<!-- EN: <<ch02>>:: Focuses on the business case for SRE, covering sublinear scaling, FinOps, and the financial/opportunity costs of unreliable systems. -->
<!-- EN: <<ch04>>:: Discusses some of the research behind adoption of SRE practices, in addition to psychological safety and how to foster a generative culture of learning and continuous improvement. -->
<!-- EN: <<ch05>>:: Provides guidance for recruiting, creating hiring pipelines, building onboarding programs, and managing retention. -->
<!-- EN: <<ch06>>:: Explores the strategic design of teams (centralized versus decentralized), maturity matrices, and how scorecards can factor into governing SRE performance. -->
<!-- EN: <<ch07>>:: Details the strategic frameworks for how SRE teams interface with product development and how to negotiate those operational boundaries. -->
<!-- EN: <<ch19>>:: Reflects on how AI is compressing the traditional software development lifecycle (SDLC) and what that means. -->
<!-- EN: <<ch21>>:: Presents a strategic vision for integrating AI into workflows, emphasizing maturity models, governance, and the organizational shift required for AI adoption. -->
<!-- EN: <<ch23>>:: Examines industry-wide strategic shifts, such as "shifting down" to platforms, treating risk as a leading indicator, and the evolving role of SREs in the era of AI. -->
<!-- === -->
<!-- AI: <<ch01,第1章「導入部：私たちの活動とその理由のモデル化」>>:: 本書で取り上げるSREの概念の全体像を読者が把握できるよう、構造的なロードマップとして機能する。 -->
<!-- AI: <<ch02,第2章「信頼性の価値」>>:: SREのビジネスケースに焦点を当て、サブリニアなスケーリング、FinOps、そして信頼性の低いシステムがもたらす財務的コストや機会費用について解説する。 -->
<!-- AI: <<ch04,第4章「SREの文化的コンテキスト」>>:: SREプラクティスの導入を支える研究のいくつかについて論じるとともに、心理的安全性や、学習と継続的改善を促す創造的な文化をいかに醸成するかについても取り上げる。 -->
<!-- AI: <<ch05,第5章「SREの人材採用、トレーニング、およびキャリア管理」>>:: 採用、採用パイプラインの作成、オンボーディングプログラムの策定、および定着率の管理に関する指針を提供する。 -->
<!-- AI: <<ch06,第6章「SREのための組織構造」>>:: チームの戦略的設計（集中型対分散型）、成熟度マトリックス、そしてスコアカードがSREのパフォーマンス管理にどのように活用できるかを探る。 -->
<!-- AI: <<ch07,第7章「SREの関与モデル」>>:: SRE チームが製品開発とどのように連携するか、またそれらの運用上の境界線をどのように調整するかについての戦略的フレームワークを詳述する。 -->
<!-- AI: <<ch19,第19章「転換点にあるSRE」>>:: AIが従来のソフトウェア開発ライフサイクル（SDLC）をどのように圧縮しているか、そしてそれが何を意味するかを考察する。 -->
<!-- AI: <<ch21,第21章「AIがSREをどのように支援するか」>>:: AIをワークフローに統合するための戦略的構想を提示し、成熟度モデル、ガバナンス、そしてAI導入に必要な組織的変革を強調する。 -->
<!-- AI: <<ch23,第23章「SREの未来」>>:: プラットフォームへの「シフトダウン」、リスクを先行指標として扱うこと、 AI時代におけるSREの役割の変容など、業界全体の戦略的変化を検証する。 -->
<!-- === -->
[第1章「導入：私たちの活動とその理由のモデル化」](ch01.html#ch01)

:   本書で扱うSREの概念の全体像を読者がつかめるように、構造的なロードマップの役割を果たします。

[第2章「信頼性の価値」](ch02.html#ch02)

:   SREのビジネスケースに焦点を当て、サブリニアなスケーリング、FinOps、信頼性の低いシステムがもたらす金銭的なコストと機会コストを扱います。

[第4章「SREの文化的背景」](ch04.html#ch04)

:   SREのプラクティスの導入を裏付ける研究のいくつかを紹介します。あわせて、心理的安全性と、学びと継続的改善の生成的な文化を育てる方法についても述べます。

[第5章「SREの採用・トレーニング・キャリア管理」](ch05.html#ch05)

:   人材の募集、採用のパイプラインの作り方、オンボーディングのプログラムの組み立て方、人材の定着の管理について、指針を示します。

[第6章「SREの組織構造」](ch06.html#ch06)

:   チームの戦略的な設計（集中型か分散型か）、成熟度マトリックス、SREの成果を管理する上でスコアカードがどのように役立つかを探ります。

[第7章「SREのエンゲージメントモデル」](ch07.html#ch07)

:   SREチームがプロダクト開発とどのように関わるか、そしてその運用上の境界をどのように交渉して決めるかについて、戦略的なフレームワークを詳しく説明します。

[第19章「転換点にあるSRE」](ch19.html#ch19)

:   AIが従来のソフトウェア開発ライフサイクル（SDLC）をどのように圧縮しつつあるか、そしてそれが何を意味するかを考察します。

[第21章「AIによるSREの支援」](ch21.html#ch21)

:   成熟度モデル、ガバナンス、AIの導入に必要な組織の変化に重点を置きながら、AIをワークフローに組み込むための戦略的な展望を示します。

[第23章「SREの未来」](ch23.html#ch23)

:   プラットフォームへの「シフトダウン」、リスクを先行指標として扱うこと、AIの時代に変わりつつあるSREの役割など、業界全体の戦略的な変化を検討します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We’ve put thought into learning paths for each of these audiences—please visit https://sre.google to see them. -->
<!-- === -->
<!-- AI: これらの各対象者に向けた学習パスについて検討を重ねた。ぜひこちらを参照してほしい https://sre.google にアクセスして確認してほしい。 -->
<!-- === -->
これらの読者層のそれぞれに向けた学習パスについても、検討を重ねました。ぜひ [*https://sre.google*](https://sre.google) にアクセスして、ご覧ください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: === Conventions Used in This Book -->
<!-- === -->
<!-- AI: === 本書で使用されている表記規則 -->
<!-- === -->
## 本書で使用する表記規則
<!-- >>> -->


<!-- <<< -->
<!-- EN: The following typographical conventions are used in this book: -->
<!-- === -->
<!-- AI: 本書では、以下の表記規則を採用している： -->
<!-- === -->
本書では、以下の表記規則を使用しています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _Italic_:: Indicates new terms, URLs, email addresses, filenames, and file extensions -->
<!-- EN: `Constant width`:: Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords -->
<!-- === -->
<!-- AI: _イタリック_:: 新しい用語、URL、メールアドレス、ファイル名、ファイル拡張子を示す -->
<!-- AI: `Constant width`:: プログラムの一覧表示や、段落内で変数名や関数名、データベース、データ型、環境変数、文、キーワードなどのプログラム要素を参照する際に使用される -->
<!-- === -->
*イタリック*

:   新しい用語、URL、メールアドレス、ファイル名、ファイル拡張子を示します。

`Constant width`

:   プログラムのリストのほか、段落の中で変数名や関数名、データベース、データ型、環境変数、文、キーワードといったプログラムの要素を参照するときに使います。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [TIP] -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: [TIP] -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここから] リス -->
:::{TIP}
<!-- >>> -->


<!-- <<< -->
<!-- EN: This element signifies a tip or suggestion. -->
<!-- === -->
<!-- AI: この要素は、ヒントや提案を表す。 -->
<!-- === -->
この要素は、ヒントや提案を表します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここまで] リス -->
:::
<!-- >>> -->


<!-- <<< -->
<!-- EN: [NOTE] -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: [NOTE] -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここから] カラス -->
:::{NOTE}
<!-- >>> -->


<!-- <<< -->
<!-- EN: This element signifies a general note. -->
<!-- === -->
<!-- AI: この要素は、一般的な注記を表す。 -->
<!-- === -->
この要素は、一般的な注記を表します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここまで] カラス -->
:::
<!-- >>> -->


<!-- <<< -->
<!-- EN: [WARNING] -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: [WARNING] -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここから] サソリ -->
:::{WARNING}
<!-- >>> -->


<!-- <<< -->
<!-- EN: This element indicates a warning or caution. -->
<!-- === -->
<!-- AI: この要素は、警告や注意を示す。 -->
<!-- === -->
この要素は、警告や注意を示します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここまで] サソリ -->
:::
<!-- >>> -->


<!-- <<< -->
<!-- EN: === Using Code Examples -->
<!-- === -->
<!-- AI: === コード例の活用 -->
<!-- === -->
## コード例の活用
<!-- >>> -->


<!-- <<< -->
<!-- EN: Supplemental material (code examples, exercises, etc.) is available for download at https://sre.google. This book is also available under the Creative Commons Attribution-Noncommercial-No Derivative Works 4.0 International Public License (CC BY-NC-ND 4.0). -->
<!-- === -->
<!-- AI: 補足資料（コード例、演習問題など）は、以下のURLからダウンロードできる。 link:https://sre.google[]からダウンロードできる。本書は、クリエイティブ・コモンズ帰属表示-非営利-改変禁止 4.0 国際パブリックライセンス（CC BY-NC-ND 4.0）の下で公開されている。 -->
<!-- === -->
補足資料（コード例、演習問題など）は、[*https://sre.google*](https://sre.google) からダウンロードできます。また、本書は、Creative Commons Attribution-Noncommercial-No Derivative Works 4.0 International Public License（CC BY-NC-ND 4.0）のもとでも公開されています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: If you have a technical question or a problem using the code examples, please email mailto:support@oreilly.com[_support@oreilly.com_]. -->
<!-- === -->
<!-- AI: 技術的な質問やコード例の使用に関する問題がある場合は、 mailto:support@oreilly.com[_support@oreilly.com_]までメールでお問い合わせください。 -->
<!-- === -->
技術的な質問や、コード例の使用に関する問題がある場合は、[*support@oreilly.com*](mailto:support@oreilly.com) までメールでお問い合わせください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: This book is here to help you get your job done. In general, if example code is offered with this book, you may use it in your programs and documentation. You do not need to contact us for permission unless you’re reproducing a significant portion of the code. For example, writing a program that uses several chunks of code from this book does not require permission. Selling or distributing examples from O’Reilly books does require permission. Answering a question by citing this book and quoting example code does not require permission. Incorporating a significant amount of example code from this book into your product’s documentation does require permission. -->
<!-- === -->
<!-- AI: 本書は、読者の業務を円滑に進めるための手助けとなることを目的としている。一般的には、本書に例題コードが掲載されている場合、読者は自身のプログラムや文書化でそれを使用してもよい。コードの相当な部分を複製する場合を除き、許可を得るために当方に連絡する必要はない。例えば、本書のコードをいくつか使用したプログラムを作成する場合、許可は必要ない。O’Reilly社の書籍に掲載されている例を販売または配布する場合は、許可が必要となる。本書を引用し、例コードを引用して質問に答える場合は、許可は必要ない。本書の例コードを相当量、製品の文書化に組み込む場合は、許可が必要となる。 -->
<!-- === -->
本書は、あなたの仕事を助けるためにあります。一般に、本書がサンプルコードを提供している場合、そのコードはあなたのプログラムやドキュメントで使用してかまいません。コードの相当な部分を複製する場合を除き、使用にあたって私たちに許可を求める必要はありません。たとえば、本書のコードのいくつかの断片を使ったプログラムを書くのに許可は必要ありません。一方、O’Reillyの書籍に掲載された例を販売または配布するには許可が必要です。本書を引用し、サンプルコードを掲載して質問に答えるのに許可は必要ありません。本書のサンプルコードを相当量、自社プロダクトのドキュメントに組み込む場合は許可が必要です。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We appreciate, but generally do not require, attribution. An attribution usually includes the title, author, publisher, and ISBN. For example: “_Site Reliability Engineering_, 2nd ed., edited by Betsy Beyer, Chris Jones, Christof Leng, David Huska, Jennifer Petoff, and Niall Richard Murphy (O’Reilly). Copyright 2026 Google LLC and Niall Murphy, 979-8-341-60768-2.” -->
<!-- === -->
<!-- AI: 帰属表示の明記は歓迎するが、一般的に要件ではない。帰属表示には通常、タイトル、著者、出版社、およびISBNが含まれる。例：「_『Site Reliability Engineering_』第2版、ベッツィ・ベイヤー、クリス・ジョーンズ、クリストフ・レン、デビッド・ハスカ、ジェニファー・ペトフ、ナイアル・リチャード・マーフィー編（O’Reilly）。 Copyright 2026 Google LLC および Niall Murphy, 979-8-341-60768-2。」 -->
<!-- === -->
帰属表示は歓迎しますが、原則として必須ではありません。帰属表示には通常、タイトル、著者、出版社、ISBNを含めます。たとえば次のようになります。「『Site Reliability Engineering』第2版、Betsy Beyer、Chris Jones、Christof Leng、David Huska、Jennifer Petoff、Niall Richard Murphy編（O’Reilly）。Copyright 2026 Google LLC and Niall Murphy, 979-8-341-60768-2。」
<!-- >>> -->


<!-- <<< -->
<!-- EN: If you feel your use of code examples falls outside fair use or the permission given above, feel free to contact us at mailto:permissions@oreilly.com[_permissions@oreilly.com_]. -->
<!-- === -->
<!-- AI: コード例の使用がフェアユースの範囲外である、または上記の許可の範囲外であると思われる場合は、 mailto:permissions@oreilly.com[_permissions@oreilly.com_]までお気軽にお問い合わせください。 -->
<!-- === -->
コード例の使用がフェアユースの範囲や上記で認めた許可の範囲を超えると思われる場合は、[*permissions@oreilly.com*](mailto:permissions@oreilly.com) までお気軽にお問い合わせください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: === O’Reilly Online Learning -->
<!-- === -->
<!-- AI: === O’Reilly Online Learning -->
<!-- === -->
## O’Reilly Online Learning
<!-- >>> -->


<!-- <<< -->
<!-- EN: [NOTE] -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: [NOTE] -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここから] カラス -->
:::{NOTE}
<!-- >>> -->


<!-- <<< -->
<!-- EN: For more than 40 years, https://oreilly.com[O’Reilly Media] has provided technology and business training, knowledge, and insight to help companies succeed. -->
<!-- === -->
<!-- AI: 40年以上にわたり、link:https://oreilly.com[O’Reilly Mediaは]、企業の成功を支援するための技術およびビジネスのトレーニング、知識、洞察を提供してきたプロバイダーである。 -->
<!-- === -->
40年以上にわたり、[O’Reilly Media](https://oreilly.com) は、企業の成功を支援するためのテクノロジーとビジネスに関するトレーニング、知識、洞察を提供してきました。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここまで] カラス -->
:::
<!-- >>> -->


<!-- <<< -->
<!-- EN: Our unique network of experts and innovators share their knowledge and expertise through books, articles, and our online learning platform. O’Reilly’s online learning platform gives you on-demand access to live training courses, in-depth learning paths, interactive coding environments, and a vast collection of text and video from O’Reilly and 200+ other publishers. For more information, visit https://oreilly.com. -->
<!-- === -->
<!-- AI: 当社独自の専門家やイノベーターのネットワークが、書籍、記事、およびオンライン学習プラットフォームを通じて知識と専門性を共有している。O’Reillyのオンライン学習プラットフォームでは、ライブトレーニングコース、詳細な学習パス、インタラクティブなコーディング環境、そしてO’Reillyおよび200社以上の出版社による膨大なテキストや動画のコレクションをオンデマンドで利用できる。詳細については、 link:https://oreilly.com[]を参照のこと。 -->
<!-- === -->
私たち独自の専門家とイノベーターのネットワークが、書籍、記事、そしてオンライン学習プラットフォームを通じて、その知識と専門性を共有しています。O’Reillyのオンライン学習プラットフォームでは、ライブのトレーニングコース、掘り下げた学習パス、インタラクティブなコーディング環境、そしてO’Reillyとほかの200社以上の出版社による膨大なテキストと動画のコレクションに、オンデマンドでアクセスできます。詳しくは [*https://oreilly.com*](https://oreilly.com) をご覧ください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: === How to Contact Us -->
<!-- === -->
<!-- AI: === 問い合わせ先 -->
<!-- === -->
## 問い合わせ先
<!-- >>> -->


<!-- <<< -->
<!-- EN: Please address comments and questions concerning this book to the publisher: -->
<!-- === -->
<!-- AI: 本書に関するコメントと質問は、出版社までお寄せください： -->
<!-- === -->
本書に関するコメントと質問は、出版社までお寄せください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: * O’Reilly Media, Inc. -->
<!-- EN: * 141 Stony Circle, Suite 195 -->
<!-- EN: * Santa Rosa, CA 95401 -->
<!-- EN: * 800-889-8969 (in the United States or Canada) -->
<!-- EN: * 707-827-7019 (international or local) -->
<!-- EN: * 707-829-0104 (fax) -->
<!-- EN: * mailto:support@oreilly.com[_support@oreilly.com_] -->
<!-- EN: * https://oreilly.com/about/contact.html -->
<!-- === -->
<!-- AI: * O’Reilly Media, Inc. -->
<!-- AI: * 141 Stony Circle, Suite 195 -->
<!-- AI: * カリフォルニア州サンタローザ 95401 -->
<!-- AI: * 800-889-8969（米国またはカナダ国内から） -->
<!-- AI: * 707-827-7019（国際または市内通話） -->
<!-- AI: * 707-829-0104 (FAX) -->
<!-- AI: * mailto:support@oreilly.com[_support@oreilly.com_] -->
<!-- AI: * https://oreilly.com/about/contact.html -->
<!-- === -->
-   O’Reilly Media, Inc.

-   141 Stony Circle, Suite 195

-   カリフォルニア州サンタローザ 95401

-   800-889-8969（米国またはカナダ国内から）

-   707-827-7019（国際または市内通話）

-   707-829-0104（FAX）

-   [*support@oreilly.com*](mailto:support@oreilly.com)

-   [*https://oreilly.com/about/contact.html*](https://oreilly.com/about/contact.html)
<!-- >>> -->


<!-- <<< -->
<!-- EN: We have a web page for this book, where we list errata and any additional information. You can access this page at __link:https://oreil.ly/SRE-2e[]__. -->
<!-- === -->
<!-- AI: この本に関するWebページを用意しており、そこでは誤植や追加情報をリストしている。このページには以下のURLからアクセスできる。 __link:https://oreil.ly/SRE-2e[]__からアクセスできる。 -->
<!-- === -->
本書のために、正誤表やその他の追加情報を掲載したWebページを用意しています。このページには [*https://oreil.ly/SRE-2e*](https://oreil.ly/SRE-2e) からアクセスできます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: For news and information about our books and courses, visit __link:https://oreilly.com[]__. -->
<!-- === -->
<!-- AI: 当社の書籍やコースに関する最新情報や詳細については、 __link:https://oreilly.com[]__をご覧ください。 -->
<!-- === -->
私たちの書籍やコースに関するニュースと情報については、[*https://oreilly.com*](https://oreilly.com) をご覧ください。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Find us on LinkedIn: __link:https://linkedin.com/company/oreilly[]__. -->
<!-- === -->
<!-- AI: LinkedInで当社をフォロー： __link:https://linkedin.com/company/oreilly[]__。 -->
<!-- === -->
LinkedInで私たちをフォローしてください：[*https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Watch us on YouTube: __link:https://youtube.com/oreillymedia[]__. -->
<!-- === -->
<!-- AI: YouTubeで視聴する： __link:https://youtube.com/oreillymedia[]__. -->
<!-- === -->
YouTubeでご覧ください：[*https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)。
<!-- >>> -->


<a id="preface_acknowledgements"></a>
<!-- <<< -->
<!-- EN: === Acknowledgments -->
<!-- === -->
<!-- AI: === 謝辞 -->
<!-- === -->
## 謝辞
<!-- >>> -->


<!-- <<< -->
<!-- EN: This book would not have been possible without the tireless efforts of our authors, technical writers, and reviewers. Matt Zelesko, Kesh Subramanian, and Jenn Petoff were this book’s sponsors within Google; their belief in this project and sharing what we’ve learned about running large-scale services was essential to making this book happen. -->
<!-- === -->
<!-- AI: 本書は、著者、テクニカルライター、およびレビューアたちのたゆまぬ努力がなければ実現しなかっただろう。マット・ゼレスコ、ケシュ・スブラマニアン、そしてジェン・ペトフは、Google内における本書のスポンサーであった。彼らがこのプロジェクトを信じ、大規模サービスの運用について我々が学んだことを共有してくれたことが、本書の出版に不可欠だった。 -->
<!-- === -->
本書は、著者、テクニカルライター、レビュアーのたゆまぬ努力なしには実現しませんでした。Matt Zelesko、Kesh Subramanian、Jenn Petoffは、Google社内での本書のスポンサーでした。このプロジェクトと、大規模なサービスの運用について私たちが学んだことの共有を、3人が信じてくれたことは、本書を実現する上で欠かせないものでした。
<!-- >>> -->


<!-- <<< -->
<!-- EN: While the authors and technical writers are specifically acknowledged in each chapter, we’d like to recognize those who contributed to each chapter by providing thoughtful input, discussion, and review. In chapter order, they are: -->
<!-- === -->
<!-- AI: 各章では著者やテクニカルライターを個別に謝辞として挙げているが、各章に対して、思慮深い意見や議論、レビューを通じて貢献してくれた方々にも感謝の意を表したい。章の順序に従って、その人々は以下の通りだ： -->
<!-- === -->
著者とテクニカルライターについては各章で個別に名前を挙げていますが、思慮深い意見、議論、レビューを通じて各章に貢献してくれた方々にも感謝したいと思います。章の順に、次の方々です。
<!-- >>> -->


<!-- <<< -->
<!-- EN: * <<ch01>>: JC van Winkel -->
<!-- EN: * <<ch02>>: Pereira Braga -->
<!-- EN: * <<ch03>>: Alex Matey, Ben Appleton, JC van Winkel, Steve McGhee -->
<!-- EN: * <<ch04>>: James Brookbank, Marcus Mitchell, Preston Yoshioka, Trisha Weir -->
<!-- EN: * <<ch05>>: Andrew Harvey, Angela Karam, Brad Lipinski, Daniel Crawford, Ed Doyle, JC van Winkel, Jess Der, Josh Kenitzer, Laura Baum, Mallory Rivera, Pim van Pelt, Preston Yoshioka, Roland Hess, Tom Cranitch -->
<!-- EN: * <<ch06>>: Hannes Eder -->
<!-- EN: * <<ch07>>: Andrew Calman, Sanjay Sha -->
<!-- EN: * <<ch08>>: Roman Seibel, Stepan Davidovic -->
<!-- EN: * <<ch09>>: Alan Antonuk, Andrei Chirila, Brice Arnould, Jake Finnegan, James Maffey, Jeffrey Borwey, Jose Andrade, Julius Plenz, Mary Koes, Peter Balsiger, Robert Lehmann, Rowan Kloti, Sidnei Silva, Stepan Davidovic, Steve McGhee, Sujay Solomon, Summit Tuladhar, Tyler Sanderson -->
<!-- EN: * <<ch10>>: Nick Soda, Trevor Mattson-Hamilton -->
<!-- EN: * <<ch11>>: Nick Soda, Trevor Mattson-Hamilton -->
<!-- EN: * <<ch12>>: David Ferguson, Theo Klein -->
<!-- EN: * <<ch13>>: Jessica Hainey, Stephen Ryan -->
<!-- EN: * <<ch14>>: Adriana Maggiore, Alex Perry, Allison Morris, Axel Freyn, Barclay Osborn, Boris Bokowski, Brian Roddy, Chris Wasik, Corinna Cortes, Eric Miller, Hariharasudhan Reghuraman, Jeff Mogul, Kieran Broadfoot, Rich Alimi, Sean Finney, Steffen Smolka, Suruchi Pundir, Thyla van der Merwe, Timon Van Overveldt, Vitaliy Shipitsyn -->
<!-- EN: * <<ch15>>: Andrew Calman, Des Keane, Tom Kennedy -->
<!-- EN: * <<ch16>>: Andrew Calman, Catalin Nicutar -->
<!-- EN: * <<ch17>>: Kieran Broadfoot -->
<!-- EN: * <<ch18>>: James Brookbank, Salim Virji -->
<!-- EN: * <<ch20>>: Carl Evankovich, Jake Prasad -->
<!-- EN: * <<ch21>>: Ioannis Papapanagiotou -->
<!-- === -->
<!-- AI: * <<ch01,第1章>>：JC van Winkel -->
<!-- AI: * <<ch02,第2章>>：ペレイラ・ブラガ -->
<!-- AI: * <<ch03,第3章>>：アレックス・マテイ、ベン・アップルトン、JC・ヴァン・ウィンケル、スティーブ・マクギー -->
<!-- AI: * <<ch04,第4章>>：ジェームズ・ブルックバンク、マーカス・ミッチェル、プレストン・吉岡、トリシャ・ウィアー -->
<!-- AI: * <<ch05,第5章>>：アンドルー・ハーヴェイ、アンジェラ・カラム、ブラッド・リピンスキー、ダニエル・クロフォード、エド・ドイル、JC・ヴァン・ウィンケル、ジェス・ダー、ジョシュ・ケニッツァー、ローラ・バウム、マロリー・リベラ、ピム・ヴァン・ペルト、プレストン・ヨシオカ、ローランド・ヘス、トム・クラニッチ -->
<!-- AI: * <<ch06,第6章>>：ハネス・エダー -->
<!-- AI: * <<ch07,第7章>>：アンドルー・カルマン、サンジェイ・シャ -->
<!-- AI: * <<ch08,第8章>>：ロマン・サイベル、ステパン・ダヴィドヴィッチ -->
<!-- AI: * <<ch09,第9章>>：アラン・アントヌク、アンドレイ・チリラ、ブライス・アルノー、ジェイク・フィネガン、ジェームズ・マフィー、ジェフリー・ボーウェイ、ホセ・アンドラーデ、 Julius・プレンツ、メアリー・コエス、ピーター・バルシガー、ロバート・レーマン、ローワン・クロティ、シドネイ・シルバ、ステパン・ダヴィドヴィッチ、スティーブ・マクギー、スジェイ・ソロモン、サミット・トゥラダール、タイラー・サンダーソン -->
<!-- AI: * <<ch10,第10章>>：ニック・ソーダ、トレバー・マットソン＝ハミルトン -->
<!-- AI: * <<ch11,第11章>>：ニック・ソーダ、トレバー・マットソン＝ハミルトン -->
<!-- AI: * <<ch12,第12章>>：デビッド・ファーガソン、テオ・クライン -->
<!-- AI: * <<ch13,第13章>>：ジェシカ・ヘイニー、スティーブン・ライアン -->
<!-- AI: * <<ch14,第14章>>：アドリアナ・マッジョーレ、アレックス・ペリー、アリソン・モリス、アクセル・フレイン、バークレー・オズボーン、ボリス・ボコウスキー、ブライアン・ロディ、クリス・ワシック、コリーナ・コルテス、エリック・ミラー、ハリハラスダン・レグハラマン、ジェフ・モーグル、キアラン・ブロードフット、リッチ・アリミ、ショーン・フィニー、ステフェン・スモルカ、スルチ・プンディル、ティラ・ファン・デル・メルウェ、ティモン・ファン・オーバーヴェルト、ヴィタリーシピツィン -->
<!-- AI: * <<ch15,第15章>>：アンドルー・カルマン、デス・キーン、トム・ケネディ -->
<!-- AI: * <<ch16,第16章>>：アンドルー・カルマン、カタリン・ニクタール -->
<!-- AI: * <<ch17,第17章>>：キアラン・ブロードフット -->
<!-- AI: * <<ch18,第18章>>：ジェームズ・ブルックバンク、サリム・ヴィルジ -->
<!-- AI: * <<ch20,第20章>>：カール・エヴァンコビッチ、ジェイク・プラサド -->
<!-- AI: * <<ch21,第21章>>：イオアニス・パパパナギオトゥ -->
<!-- === -->
-   [第1章](ch01.html#ch01)：JC van Winkel

-   [第2章](ch02.html#ch02)：Pereira Braga

-   [第3章](ch03.html#ch03)：Alex Matey、Ben Appleton、JC van Winkel、Steve McGhee

-   [第4章](ch04.html#ch04)：James Brookbank、Marcus Mitchell、Preston Yoshioka、Trisha Weir

-   [第5章](ch05.html#ch05)：Andrew Harvey、Angela Karam、Brad Lipinski、Daniel Crawford、Ed Doyle、JC van Winkel、Jess Der、Josh Kenitzer、Laura Baum、Mallory Rivera、Pim van Pelt、Preston Yoshioka、Roland Hess、Tom Cranitch

-   [第6章](ch06.html#ch06)：Hannes Eder

-   [第7章](ch07.html#ch07)：Andrew Calman、Sanjay Sha

-   [第8章](ch08.html#ch08)：Roman Seibel、Stepan Davidovic

-   [第9章](ch09.html#ch09)：Alan Antonuk、Andrei Chirila、Brice Arnould、Jake Finnegan、James Maffey、Jeffrey Borwey、Jose Andrade、Julius Plenz、Mary Koes、Peter Balsiger、Robert Lehmann、Rowan Kloti、Sidnei Silva、Stepan Davidovic、Steve McGhee、Sujay Solomon、Summit Tuladhar、Tyler Sanderson

-   [第10章](ch10.html#ch10)：Nick Soda、Trevor Mattson-Hamilton

-   [第11章](ch11.html#ch11)：Nick Soda、Trevor Mattson-Hamilton

-   [第12章](ch12.html#ch12)：David Ferguson、Theo Klein

-   [第13章](ch13.html#ch13)：Jessica Hainey、Stephen Ryan

-   [第14章](ch14.html#ch14)：Adriana Maggiore、Alex Perry、Allison Morris、Axel Freyn、Barclay Osborn、Boris Bokowski、Brian Roddy、Chris Wasik、Corinna Cortes、Eric Miller、Hariharasudhan Reghuraman、Jeff Mogul、Kieran Broadfoot、Rich Alimi、Sean Finney、Steffen Smolka、Suruchi Pundir、Thyla van der Merwe、Timon Van Overveldt、Vitaliy Shipitsyn

-   [第15章](ch15.html#ch15)：Andrew Calman、Des Keane、Tom Kennedy

-   [第16章](ch16.html#ch16)：Andrew Calman、Catalin Nicutar

-   [第17章](ch17.html#ch17)：Kieran Broadfoot

-   [第18章](ch18.html#ch18)：James Brookbank、Salim Virji

-   [第20章](ch20.html#ch20)：Carl Evankovich、Jake Prasad

-   [第21章](ch21.html#ch21)：Ioannis Papapanagiotou
<!-- >>> -->


<!-- <<< -->
<!-- EN: We very much appreciate the thoughtful and in-depth feedback that we received from external reviewers: Daria Barteneva, David Blank-Edelman, Matt Brown, Shilpa Daga, Chris Devers, Noah Gift, David Hixson, Laura Nolan, John O’Connor, Matt Olson, Lipi Deepaakshi Patnaik, J. Paul Reed, Vishwesh Ravi Shrimali, Andrea Spadaccini, Todd Underwood, and Jesse van Herk. Thank you also to Randall Munroe for letting us use his xkcd comic "Is It Worth the Time?". -->
<!-- === -->
<!-- AI: 外部のレビューアからいただいた、思慮深く詳細なフィードバックに深く感謝する。ダリア・バルテネヴァ、デビッド・ブランク＝エデルマン、マット・ブラウン、シルパ・ダガ、クリス・デヴァース、ノア・ギフト、デビッド・ヒクソン、ローラノーラン、ジョン・オコナー、マット・オルソン、リピ・ディーパクシ・パトナイク、J・ポール・リード、ヴィシュウェシュ・ラヴィ・シュリマリ、アンドレア・スパダッチーニ、トッド・アンダーウッド、そしてジェシー・ヴァン・ヘルク。また、xkcdのコミック「Is It Worth the Time?」の使用を許可してくれたランドール・マンローにも感謝する。 -->
<!-- === -->
外部のレビュアーの方々からいただいた、思慮深く掘り下げたフィードバックに深く感謝します。Daria Barteneva、David Blank-Edelman、Matt Brown、Shilpa Daga、Chris Devers、Noah Gift、David Hixson、Laura Nolan、John O’Connor、Matt Olson、Lipi Deepaakshi Patnaik、J. Paul Reed、Vishwesh Ravi Shrimali、Andrea Spadaccini、Todd Underwood、Jesse van Herkの皆さんです。また、xkcdのコミック「Is It Worth the Time?」の使用を許可してくれたRandall Munroeにも感謝します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We would like to extend special thanks to Shylaja Nukala, who generously gave of the time of her technical writers and supported their necessary and valued efforts wholeheartedly. Henry Faulkner has been instrumental in making all the logistics of our working sessions magically "just work." A big thanks to Amanda Corey for her timely and thoughtful review of large swaths of this book. -->
<!-- === -->
<!-- AI: 特に、シャイラジャ・ヌカラ氏に心からの感謝を捧げたい。同氏は、テクニカルライターたちの時間を惜しみなく割いてくれ、彼らの必要かつ貴重な取り組みを心から支援してくれた。ヘンリー・フォークナー氏は、作業セッションのあらゆる手配を魔法のように「ただうまくいく」ようにする上で、極めて重要な役割を果たした。本書の大部分をタイムリーかつ丁寧に校閲してくれたアマンダ・コーリー氏にも大いに感謝する。 -->
<!-- === -->
Shylaja Nukalaには、特別な感謝を伝えたいと思います。Shylajaは、配下のテクニカルライターの時間を惜しみなく割き、その必要で貴重な取り組みを心から支えてくれました。Henry Faulknerは、作業セッションのあらゆる段取りを、魔法のように「とにかくうまくいく」ようにする上で、大きな役割を果たしてくれました。本書の広い範囲を、時宜を得て思慮深くレビューしてくれたAmanda Coreyにも、大いに感謝します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: The editors would also like to personally thank the following people: -->
<!-- === -->
<!-- AI: 編集者一同は、以下の皆様にも個人的に感謝の意を表したい。 -->
<!-- === -->
また、編者それぞれから、次の方々に個人的に感謝を伝えたいと思います。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _Betsy Beyer:_ To Jenn and Kesh, for their incredible mentorship and on-the-ground support in getting this project over the line. To Polly, Trudy, Gregg, and Mary for always inspiring me to put my best foot forward. To Elliott, the Beyers, the Simpsons and Todds, and my grandparents for existential happiness. -->
<!-- === -->
<!-- AI: __ベッツィ・ベイヤー：__このプロジェクトを成功へと導くために、素晴らしいメンターシップと現場でのサポートをしてくれたジェンとケッシュに。常に私が最善を尽くせるよう励ましてくれたポリー、トゥルーディ、グレッグ、メアリーに。実存的な幸福を与えてくれたエリオット、ベイヤー家、シンプソン家、トッド家、そして私の祖父母に。 -->
<!-- === -->
Betsy Beyer：このプロジェクトを最後までやり遂げるための、素晴らしいメンターシップと現場での支援をくれたJennとKeshへ。いつも私が最善を尽くせるよう励ましてくれたPolly、Trudy、Gregg、Maryへ。実存的な幸福をくれたElliott、Beyer家、Simpson家とTodd家、そして祖父母へ。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _Chris Jones:_ To everyone I’ve worked with and learnt from over the years. To Betsy, Christof, David, Jenn, and Niall, who made this project a joy. And to Sally, Sprout, and my family, for everything. -->
<!-- === -->
<!-- AI: __クリス・ジョーンズ：__長年にわたり共に働き、多くを学ばせてくれたすべての人々に__。__このプロジェクトを喜びに満ちたものにしてくれたベッツィ、クリストフ、デビッド、ジェン、そしてナイアルに。そして、サリー、スプラウト、そして私の家族に、すべてに感謝する。 -->
<!-- === -->
Chris Jones：長年にわたって一緒に働き、多くを学ばせてくれたすべての人へ。このプロジェクトを楽しいものにしてくれたBetsy、Christof、David、Jenn、Niallへ。そして、Sally、Sprout、家族へ。すべてに感謝します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _Christof Leng:_ To my wife Vera and our sons Samson, Adam, and Joshua. You are my life. To my mother and siblings for helping me become who I am. To all the great people at Google I have worked with and who helped me learn and grow. To Betsy, Chris, David, Jenn, and Niall for letting me tag along. It’s an incredible honor. -->
<!-- === -->
<!-- AI: __クリストフ・レン：__妻のヴェラ、そして息子のサムソン、アダム、ジョシュアへ。君たちは私の人生そのものだ。今の私があるのは、母と兄弟姉妹の支えがあったからだ。 Googleで共に働き、私の学びと成長を支えてくれた素晴らしい仲間全員へ。ベッツィー、クリス、デビッド、ジェン、そしてナイアルには、このプロジェクトに参加させてくれたことに感謝する。これは信じられないほどの光栄だ。 -->
<!-- === -->
Christof Leng：妻のVera、そして息子のSamson、Adam、Joshuaへ。あなたたちは私の人生そのものです。今の私になれるよう助けてくれた母ときょうだいへ。Googleで一緒に働き、私の学びと成長を助けてくれた、素晴らしい人たちみんなへ。私を仲間に加えてくれたBetsy、Chris、David、Jenn、Niallへ。信じられないほどの光栄です。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _David Huska:_ To my parents. To all the engineers whose imagination and reason I stand on every day. To my coauthors, whose experience and skill made this book a reality. And to anyone who’s ever learned they were on-call for a service by receiving a page for it. -->
<!-- === -->
<!-- AI: __デビッド・ハスカ：__両親へ。そして、私が日々その想像力と推論の土台の上に立っているすべてのエンジニアたちへ。共著者たちへ――彼らの経験とスキルがこの本を現実のものにしてくれた。そして、サービス呼び出し当番であることを、ページ通知を受け取って初めて知ったことのあるすべての人へ。 -->
<!-- === -->
David Huska：両親へ。私が日々その想像力と理性の上に立っている、すべてのエンジニアへ。経験と技能でこの本を現実のものにしてくれた共著者たちへ。そして、あるサービスの呼び出しを受けて初めて、自分がそのサービスのオンコール担当だと知ったことのある、すべての人へ。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _Jennifer Petoff:_ To Betsy—who knew that the SRE Book would be the start of a decade of collaboration and friendship? To Niall, for bringing me on board to program manage his passion project to write a book about SRE—which became the coolest thing that I worked on in almost two decades at Google. So grateful that we got to get the band back together (and even added a couple of new members!) to write this second edition. To my husband Scott, for being so supportive of all my SRE-fueled adventures and for coming along for the ride. -->
<!-- === -->
<!-- AI: __ジェニファー・ペトフ：__ベッツィへ――『SRE Book』が、10年にわたるコラボレーションと友情の始まりになると、誰が予想できただろうか？ナイアルへ、 SREに関する本を書くという彼の情熱的なプロジェクトのプログラムマネージャーとして私をチームに迎え入れてくれたことに――それは、Googleでの20年近くの間で私が携わった中で最も素晴らしい仕事となった。この第2版を執筆するために、再びチームが再結集できたこと（しかも新しいメンバーも数人加わったこと！）に心から感謝している。私の夫スコットへ。私のSREに突き動かされたあらゆる冒険を心から支えてくれ、その旅に同行してくれたことに感謝する。 -->
<!-- === -->
Jennifer Petoff：Betsyへ。SRE本が、10年にわたるコラボレーションと友情の始まりになると、誰が想像したでしょうか。SREについての本を書くという、Niallが情熱を注いだプロジェクトのプログラムマネージャーとして、私を迎え入れてくれたNiallへ。そのプロジェクトは、Googleでの20年近くのあいだに私が携わった中で、最高にすてきな仕事になりました。この第2版を書くために、昔の仲間がまた集まれたこと（しかも新しいメンバーが2人加わりました！）に、心から感謝しています。SREに突き動かされた私の冒険のすべてをいつも支え、一緒に付き合ってくれた夫のScottへ。
<!-- >>> -->


<!-- <<< -->
<!-- EN: _Niall Richard Murphy:_ To Léan, Oisín, and Fiachra, the reasons I do all this. To Kay, forever and endlessly. To the Grays (yes, all of you). To Paul, in a sun-dappled glade. To Todd, without artifice. To Cian, amiably and lovably intransigent. To this weird thing, whatever it is, that I do, that I’d previously never heard of and I’m still not quite sure I understand, but that remains fascinating 20 years on. To the elegiac future. -->
<!-- === -->
<!-- AI: __ナイアル・リチャード・マーフィー：__レアン、オイシン、フィアクラへ。君たちが、私がこれらすべてを行う理由だ。ケイへ、永遠に、そして限りなく。グレイ一家へ（そう、君たち全員だ）。ポールへ、木漏れ日の差し込む林間から。トッドへ、飾らないままに。キアンへ、愛嬌たっぷりで Lovableな頑固者よ。私がやっているこの奇妙なもの――それが何であれ――へ。以前は聞いたこともなく、今でも完全には理解できていないけれど、20年経った今もなお魅力的であり続けるものへ。哀愁を帯びた未来へ。 -->
<!-- === -->
Niall Richard Murphy：私がこのすべてをする理由である、Léan、Oisín、Fiachraへ。Kayへ、いつまでも、限りなく。Gray家へ（そう、あなたたち全員へ）。Paulへ、木もれ日の差す林の中で。Toddへ、飾ることなく。Cianへ、愛想よく、愛すべき頑固さのままで。私がしている、この奇妙なもの（それが何であれ）へ。以前は聞いたこともなく、今でも理解できているのかよく分からないけれど、20年たった今も魅力的であり続けているものへ。哀愁を帯びた未来へ。
<!-- >>> -->


[^1]: ただし、いくつかの考察については [第19章](ch19.html#ch19) を参照してください！
