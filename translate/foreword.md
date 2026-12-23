<a id="foreword"></a>
<!-- <<< -->
<!-- EN: == Foreword -->
<!-- === -->
<!-- AI: == 序文 -->
<!-- === -->
# 序文
<!-- >>> -->


<!-- <<< -->
<!-- EN: The first edition of _Site Reliability Engineering_ was published a decade ago, and at the time we weren’t sure how much interest there would be in its content. The SRE Book, as it became known, captured much of our accumulated knowledge, experiences, best practices, and ideas for operating Google-scale distributed systems. However, we were concerned that what we wrote about might be too esoteric or Google-specific to be broadly useful. We thought that perhaps a few thousand people might read our book, and fewer still would put it into practice. -->
<!-- === -->
<!-- AI: 『_Site Reliability Engineering_』の第1版が刊行されたのは 10年前のことだが、当時はそのコンテンツにどれほどの関心が寄せられるか確信が持てなかった。「SREブック」として知られるようになったこの本は、Google規模の分散システムを運用するための我々の蓄積された知識、経験、ベストプラクティス、そしてアイデアの多くを網羅していた。しかし、我々が書いた内容が専門的すぎたり、Google特有のものだったりして、広く役立つものではないのではないかと懸念していた。おそらく数千人がこの本を読み取り、実際に実践に移す人はさらに少ないだろうと考えていた。 -->
<!-- === -->
初版の『SRE サイトリライアビリティエンジニアリング』が刊行されたのは10年前のことで、当時の私たちは、その内容にどれほどの関心が寄せられるのか確信が持てませんでした。「SRE本」として知られるようになったこの本には、Google規模の分散システムを運用するために私たちが蓄積してきた知識、経験、ベストプラクティス、アイデアの多くが収められていました。しかし、私たちが書いた内容は専門的すぎたり、Googleに特有すぎたりして、広く役立つものにはならないのではないかと懸念していました。おそらく数千人がこの本を読み、それを実践に移す人はさらに少ないだろうと考えていました。
<!-- >>> -->


<!-- <<< -->
<!-- EN: I am pleased to say that we may have _slightly_ underestimated the interest in our material. Adoption exceeded our wildest expectations, and it has become one of O’Reilly’s most popular books. Engineers and organizations across the industry have incorporated ideas, terminology, and challenges from the SRE Book into their own thinking and practices, often finding their own way of implementing, incorporating, or extending the concepts we covered. In the same period, SRE as a discipline has grown and matured, largely outside of Google itself. Within Google SRE, we are both proud of what we have achieved and happy that we have been successful in sharing it. -->
<!-- === -->
<!-- AI: 嬉しいことに、私たちはこの内容に対する関心を __少しばかり__過小評価していたようだ。採用状況は私たちの期待をはるかに超え、この本はオライリー社で最も人気のある書籍の一つとなった。業界全体のエンジニアや組織が、『SRE Book』のアイデアや用語、課題を自らの考え方や実践に取り入れ、私たちが扱った概念を独自の方法で実装、組み込み、あるいは拡張しているケースが数多く見られる。同じ期間に、SREという分野は、主にGoogle社外において成長し、成熟していった。 GoogleのSREチームとしては、自分たちが成し遂げた成果を誇りに思うと同時に、それを共有することに成功したことを嬉しく思っている。 -->
<!-- === -->
嬉しいことに、私たちはこの内容への関心を「少しばかり」過小評価していたのかもしれません。普及の度合いは私たちの期待をはるかに超え、この本はO’Reillyで最も人気のある書籍の1つになりました。業界全体のエンジニアや組織が、SRE本のアイデア、用語、課題を自分たちの考え方やプラクティスに取り入れ、多くの場合、私たちが扱った概念を実装し、取り込み、あるいは拡張する独自の方法を見いだしてきました。同じ期間に、分野としてのSREは、主にGoogleの外で成長し、成熟してきました。GoogleのSRE組織にいる私たちは、成し遂げてきたことを誇りに思うと同時に、それをうまく共有できたことを嬉しく思っています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: With another decade of SRE behind us, we also have several new observations about the profession and industry that are worth sharing and that form the subtext for much of what is in this second edition. -->
<!-- === -->
<!-- AI: SREのさらなる10年を経て、私たちはこの専門分野や業界について、共有する価値のあるいくつかの新たな知見を得た。それらは、この第2版の多くの内容の背景をなしている。 -->
<!-- === -->
SREのさらなる10年を経て、私たちには、この職業と業界について、共有する価値のある新たな知見もいくつかあります。それらは、この第2版の内容の多くの背景をなしています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: First, we find it notable that the growth of SRE has not come at the expense of other approaches to systems management. The You-Build-It-You-Run-It (YBIYRI) approach continues to be a default for many organizations, including several inside Google, and is often the optimal choice early in a service’s life. Many of the technical principles covered in the SRE Book—progressive rollout, circuit breakers, cascading failure protection—are independent of the organizational principles, and services that incorporate these technical principles often find less early utility in also adopting SRE organizational structures. This is a sign of progress! -->
<!-- === -->
<!-- AI: まず注目すべきは、SREの成長が、システム管理における他のアプローチを犠牲にして実現したものではないという点だ。「You-Build-It-You-Run-It（YBIYRI）」というアプローチは、Google内部のいくつかの組織を含め、多くの組織において依然としてデフォルトの選択肢であり、サービスのライフサイクルの初期段階では、しばしば最適な選択となる。『SRE Book』で取り上げられている技術的原則の多く――段階的ロールアウト、サーキットブレーカー、連鎖的障害対策――は、組織的原則とは独立しており、これらの技術的原則を取り入れているサービスでは、SREの組織構造も同時に採用することの初期段階での有用性が低い場合が多い。これは進歩の証だ！ -->
<!-- === -->
第一に、SREの成長が、システム管理のほかのアプローチを犠牲にして実現したものではないことは、注目に値します。You-Build-It-You-Run-It（YBIYRI）のアプローチは、Googleの中のいくつかの組織を含め、多くの組織で今もデフォルトの選択肢であり、サービスのライフサイクルの初期段階では、最適な選択であることがよくあります。SRE本で取り上げた技術的な原則の多く（段階的なロールアウト、サーキットブレーカー、カスケード障害の防止）は、組織の原則とは独立しています。そして、これらの技術的な原則を取り入れたサービスでは、SREの組織構造まであわせて採用することの有用性が、初期段階では小さいことがよくあります。これは進歩の証です！
<!-- >>> -->


<!-- <<< -->
<!-- EN: With this continued heterogeneity of operational models, however, we have also observed cases where services and teams that started as YBIYRI have grown to the point where SRE’s organizational design would be more efficient for them, but inertia or even bias impedes the change. Here, a quantitative benchmark is useful to help teams assess their current state. As of this writing, across Google: -->
<!-- === -->
<!-- AI: しかし、運用モデルのこうした多様性が続く中で、当初はYBIYRIとしてスタートしたサービスやチームが、 SREの組織設計の方が効率性が高いほどに成長したにもかかわらず、惰性やバイアスさえもが変化を妨げているケースも見受けられる。こうした場合、チームが現状を評価する上で、定量的なベンチマークが役立つ。本稿執筆時点で、Google全体では： -->
<!-- === -->
しかし、このように運用モデルの多様性が続くなかで、YBIYRIとして始まったサービスやチームが、SREの組織設計の方が効率的になるところまで成長しているのに、惰性や、さらにはバイアスまでもが変化を妨げているケースも見てきました。こうした場合には、チームが現状を評価するのに、定量的なベンチマークが役立ちます。本書の執筆時点で、Google全体では次のとおりです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: * SRE is less than 4% of total engineering headcount. -->
<!-- EN: * Production work consumes less than 15% of total engineering time. -->
<!-- === -->
<!-- AI: * SREはエンジニアリング部門の合計人員の4％未満だ。 -->
<!-- AI: * 本番環境での作業は、エンジニアリング合計時間の15％未満を占めるに過ぎない。 -->
<!-- === -->
-   SREは、エンジニアリング部門の総人員の4%未満だ。

-   プロダクション環境の作業に費やされるのは、エンジニアリング部門の総時間の15%未満だ。
<!-- >>> -->


<!-- <<< -->
<!-- EN: These figures represent a moment in time, and we expect them to further improve over the coming years as we move more toil work into automation. However, we have found this quantitative benchmark to be compelling, since many software as a service (SaaS) teams spend 30%+ of their total engineering time on production work and toil. Faced with the evidence that a sub-4% team can reduce engineering toil by half, the provocative question "Would you like to free up more than 10% of your headcount for feature development?" is often persuasive. Few engineering leaders will turn down extra engineers, and the roughly 4:1 return in engineering cycles on an investment in SRE is a straightforward way for them to get those extra engineers. SRE’s core proposition has thus become even stronger as evidence, technology, and practice have accumulated. -->
<!-- === -->
<!-- AI: これらの数値は特定の時点でのものであり、今後数年間で、ルーチン作業をさらに自動化に移行していくにつれて、さらに改善されることを期待している。しかし、多くのSaaS（Software as a Service）チームが、エンジニアリング時間の合計30％以上を本番環境の運用作業やルーチン作業に費やしていることを考えると、この定量的なベンチマークは説得力がある。 4％未満のチームであればエンジニアリングのルーチン作業を半減できるという証拠を前に、「機能開発のために人員の10％以上を解放したいか？」という挑発的な質問は、往々にして説得力を持つ。追加のエンジニアを断るエンジニアリングリーダーはほとんどおらず、 SREへの投資によるエンジニアリングサイクルの約4対1のリターンは、彼らにとってその追加のエンジニアを確保するための最も直接的な手段となる。こうして、証拠、技術、そして実践が蓄積されるにつれ、SREの中核となる提案はさらに強固なものとなった。 -->
<!-- === -->
これらの数値はある時点のものであり、今後数年のうちに、より多くのトイルを自動化に移していくにつれて、さらに改善すると見込んでいます。それでも、多くのSaaS（Software as a Service）チームがエンジニアリングの総時間の30%以上をプロダクション環境の作業とトイルに費やしていることから、この定量的なベンチマークには説得力があることが分かっています。人員の4%に満たないチームでエンジニアリングのトイルを半減できるという証拠を前にすると、「人員の10%以上を機能開発に振り向けられるようにしたくありませんか？」という挑発的な問いは、多くの場合、説得力を持ちます。追加のエンジニアを断るエンジニアリングリーダーはほとんどいません。そして、SREへの投資がエンジニアリングの工数で約4対1のリターンを生むことは、リーダーがその追加のエンジニアを手に入れるための分かりやすい方法です。こうして、証拠、技術、実践が積み重なるにつれて、SREの中核となる提案は、さらに強固なものになりました。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Second, over the last decade we increasingly encountered the limits of reliability by policy, and we have been replacing it with reliability by default. We gradually observed that SRE teams across Google had successfully developed automation and tooling for specific classes of tasks, but with three key challenges: -->
<!-- === -->
<!-- AI: 第二に、過去10年間で我々は「ポリシーによる信頼性」の限界にますます直面するようになり、それを「デフォルトによる信頼性」に置き換えてきた。Google全体のSREチームが特定の種類のタスク向けに自動化やツールの開発に成功していることは徐々に確認できたが、そこには3つの主要な課題があった： -->
<!-- === -->
第二に、この10年で、私たちは「ポリシーによる信頼性」の限界にますます突き当たるようになり、それを「最初から備わる信頼性」に置き換えてきました。Google全体のSREチームが、特定の種類のタスクに向けた自動化とツール群の開発には成功していたものの、そこには3つの主要な課題があることが、徐々に見えてきました。
<!-- >>> -->


<!-- <<< -->
<!-- EN: . Individual SRE teams developed tools that solved their specific use cases but did not work for all other teams. Thus, instead of a single way to (say) roll out a configuration change globally, there were several distinct solutions, each tailored to a subset of systems: stateless versus stateful, regional versus global, etc. Each system had a large enough group of users that it was self-sustaining, and each tried to gain additional adherents in order to get more developers contributing to its codebase. -->
<!-- EN: . As our collective understanding of reliability principles continued to evolve, each individual system often did not immediately implement the latest findings. Thus, SRE had an excellent set of _policies_ governing reliability—for example, "all rollouts to 99.95%+ reliable systems shall be progressive"—but it was up to many individual teams to translate these policies into their specific tools and correctly implement them, and any team that used a tool or system that hadn’t implemented the latest policies would be exposed to increased reliability risk. -->
<!-- EN: . Finally, since reliability tooling was up to individual SRE teams, there was no need for them to adopt the existing systems. If a new type of service didn’t neatly work with one of the existing tools, SRE teams were free to create their own—often missing several of the hard-won lessons encoded in existing systems, and again increasing their services’ reliability risk. -->
<!-- === -->
<!-- AI: . 個々のSREチームは、自分たちの特定のユースケースを解決するツールを開発したが、他のすべてのチームには通用しなかった。そのため、（例えば）設定変更をグローバルに展開する単一の方法は存在せず、システムのサブセットごとに最適化されたいくつかの異なる解決策が存在していた。ステートレス対ステートフル、リージョナル対グローバルなどだ。各システムには持続可能性を保てるほど十分なユーザグループがあり、各チームはより多くの開発者がコードベースに貢献するよう、さらなる支持者を獲得しようと試みていた。 -->
<!-- AI: . 信頼性の原則に関する我々の集合的な理解が進化し続ける中、個々のシステムは、最新の発見を直ちに実装しないことが多かった。したがって、SREには信頼性を管理する優れた一連の__ポリシーが__ 存在していた――例えば、「信頼性が99.95%以上のシステムへのすべてのロールアウトは段階的に行うこと」など――が、これらのポリシーを個々のチームのツールに反映させ、正しく実装するのは各チーム次第であり、最新のポリシーが実装されていないツールやシステムを使用するチームは、信頼性リスクの増加にさらされることになっていた。 -->
<!-- AI: . 最後に、信頼性ツールの選択は個々のSREチームに委ねられていたため、既存のシステムを採用する必要はなかった。新しいタイプのサービスが既存のツールのいずれともうまく連携しない場合、SREチームは自由に独自のツールを作成できた――その結果、既存システムにエンコーディングされた、苦労の末に得られた教訓のいくつかが欠落し、再びサービスの信頼性リスクを高めることとなった。 -->
<!-- === -->
1.  個々のSREチームが開発したツールは、そのチームに固有のユースケースは解決できても、ほかのすべてのチームで使えるものではなかった。そのため、たとえば設定の変更をグローバルにロールアウトする方法が1つにまとまっておらず、システムの一部（ステートレスかステートフルか、リージョン単位かグローバルか、など）にそれぞれ合わせた、いくつもの異なる解決策があった。どのシステムにも、それだけで存続できるほど多くのユーザーがいて、どのシステムも、より多くの開発者にコードベースへ貢献してもらおうと、支持者をさらに増やそうとしていた。

2.  信頼性の原則について私たちが共有する理解が進化し続けるなかで、個々のシステムが最新の知見をすぐに実装しないことはよくあった。そのため、SREには、信頼性を律する優れた「ポリシー」がそろっていた（たとえば、「信頼性が99.95%以上のシステムへのロールアウトは、すべて段階的に行うこと」）。しかし、それらのポリシーをそれぞれのツールに落とし込み、正しく実装するのは、多くの個々のチームに任されていた。そして、最新のポリシーを実装していないツールやシステムを使うチームは、どこも信頼性のリスクが高まった状態に置かれていた。

3.  最後に、信頼性のためのツール群は個々のSREチームに任されていたので、SREチームが既存のシステムを採用する必要はなかった。新しい種類のサービスが既存のツールのどれともうまく合わなければ、SREチームは自由に独自のツールを作れた。その結果、既存のシステムに組み込まれていた、苦労して得た教訓のいくつかが抜け落ちることが多く、ここでもサービスの信頼性のリスクを高めていた。
<!-- >>> -->


<!-- <<< -->
<!-- EN: The combination of these three issues led to both duplicative engineering work—_N_ systems each implementing _K_ policies—and a number of avoidable outages. The latter issue was eventually dubbed "Treynor’s Lament" after I repeatedly observed during postmortems that "There are no new outages at Google, only new instances of old outages." The solution was simple, though not easy: -->
<!-- === -->
<!-- AI: これら3つの問題が重なり、 _N個のシステムが_ __それぞれK個の__ポリシーを実装するという重複したエンジニアリング作業と、数多くの回避可能なサービス停止を引き起こした。後者の問題は、私が事後検証の場で「Googleには新しいサービス停止など存在せず、古いサービス停止の新たなインスタンスがあるだけだ」と繰り返し指摘したことから、最終的に「トレイナーの嘆き」と呼ばれるようになった。解決策は単純だったが、容易ではなかった： -->
<!-- === -->
これら3つの問題が重なって、重複したエンジニアリング作業（N個のシステムがそれぞれK個のポリシーを実装する）と、回避できたはずの数多くのサービス障害の両方が生じました。後者の問題は、私がポストモーテムの場で「Googleには新しいサービス障害はない。あるのは古いサービス障害の新しい事例だけだ」と繰り返し指摘したことから、やがて「Treynorの嘆き」と呼ばれるようになりました。解決策は、容易ではないものの、単純なものでした。
<!-- >>> -->


<!-- <<< -->
<!-- EN: . Standardize all teams on a single system for each class of reliability practice (e.g., configuration change management). -->
<!-- EN: . _Mandate_ that all SRE teams use only that system for automating their changes. -->
<!-- === -->
<!-- AI: . 信頼性プラクティスの各分類（例：構成変更管理）について、すべてのチームを単一のシステムに標準化する。 -->
<!-- AI: . すべてのSREチームに対し、変更の自動化にはそのシステムのみを使用することを__義務付ける__。 -->
<!-- === -->
1.  信頼性のプラクティスの種類ごとに（たとえば、設定の変更管理）、すべてのチームを1つのシステムに統一する。

2.  すべてのSREチームに、変更の自動化にはそのシステムだけを使うことを「義務付ける」。
<!-- >>> -->


<!-- <<< -->
<!-- EN: The combination of these two requirements was called Convergence and was a program that spanned much of the past decade. Convergence was combined with an increased extra-SRE development focus on common tooling; together, the two produced what we now call the Google Production Platform (GPP). We call this combination reliability by default, because any new SRE team will adopt GPP, extend it as necessary to work with its specific service, and in so doing inherit all of Google’s collective reliability experience. -->
<!-- === -->
<!-- AI: これら2つの要件を組み合わせたものは「Convergence」と呼ばれ、過去10年の大半にわたるプログラムとなった。Convergenceは、 SRE以外の開発部門による共通ツールへの注力の強化と組み合わされ、これら2つが相まって、現在「Google プロダクション・プラットフォーム（GPP）と呼ばれるものを生み出した。我々はこれを「デフォルトでの信頼性」と呼んでいる。なぜなら、新しいSREチームはGPPを採用し、特定のサービスに合わせて必要に応じて拡張し、そうすることで Googleが蓄積してきた信頼性に関する知見のすべてを継承することになるからだ。 -->
<!-- === -->
これら2つの要件の組み合わせは「Convergence」と呼ばれ、過去10年の大半にわたって続いたプログラムでした。Convergenceは、SRE以外の開発部門が共通のツール群にいっそう注力するようになったことと組み合わされ、この2つが合わさって、現在私たちがGoogle Production Platform（GPP）と呼んでいるものが生まれました。私たちはこの組み合わせを「最初から備わる信頼性」と呼んでいます。新しいSREチームはどこもGPPを採用し、担当するサービスで使えるように必要に応じて拡張し、そうすることで、Googleが組織として積み重ねてきた信頼性の経験のすべてを受け継ぐからです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: It is worth noting that the Convergence change was not popular with the SRE teams for which it required changing systems, and thus more short-term work! However, there is no arguing with the result: with an SRE team that has maintained a fixed <5% ratio of total engineering headcount, Google has observed an integer (>2!) step-function improvement in its total outage frequency × scope × duration since implementing Convergence. -->
<!-- === -->
<!-- AI: なお、コンバージェンスの変更は、システムの変更を余儀なくされ、結果として短期的な作業が増えることになったSRE チームからは人気がなかった点は注目に値する！しかし、その結果については異論の余地はない。エンジニアリング部門の総人員に占めるSREチームの割合を5%未満に固定して維持してきたGoogleでは、コンバージェンスの実装以来、総ダウンタイムの頻度×範囲×継続時間の積において、整数倍（2倍以上！）のステップ関数的な改善が見られている。 -->
<!-- === -->
注目すべきことに、Convergenceによる変更は、システムを変える必要があり、そのぶん短期的な作業が増えたSREチームには、評判がよくありませんでした！ しかし、結果には異論の余地がありません。エンジニアリング部門の総人員に対するSREチームの比率を5%未満に固定して維持しながら、GoogleはConvergenceの実施以来、サービス障害の頻度×範囲×持続時間の総計で、整数倍（2倍を超える！）のステップ関数的な改善を確認しています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Third, we continue to find that the early decisions to hold a consistent hiring and skills bar for SRE and product developers but to keep the SRE organization distinct from engineering are both critical to the team’s ability to deliver the earlier-cited 4:1 engineering efficiency gain of an investment in SRE relative to YBIYRI. Part of the benefit comes from SRE teams’ ability to maintain focus and priority: while feature needs often change quarter to quarter (and sometimes more frequently), SRE teams can remain focused on and personally invested in optimizing reliability and feature velocity. Another part of the benefit is that SREs regularly move out of the team and into other parts of Google software engineering, bringing with them both the experience and the culture from SRE. -->
<!-- === -->
<!-- AI: 第三に、SREとプロダクト開発者に対して一貫した採用基準とスキル基準を設ける一方で、SRE組織をエンジニアリング部門とは区別して維持するという初期の決定が、前述のYBIYRIと比較したSREへの投資による 4:1というエンジニアリング効率性の向上を実現する上で、いずれも極めて重要であることが引き続き発見されている。この利点の一部は、SRE チームが焦点と優先順位を維持できる能力に由来する。機能要件は四半期ごとに（時にはそれ以上の頻度で）変化することが多いが、SREチームは信頼性と機能開発速度の最適化に焦点を合わせ続け、個人的にも深く関与し続けることができる。もう一つの利点は、SREが定期的にチームを離れ、Googleのソフトウェアエンジニアリングの他の部門へ異動し、 SREでの経験と文化の両方を持ち込むことだ。 -->
<!-- === -->
第三に、初期に下した2つの決定が、先に挙げた、YBIYRIと比べたSREへの投資による4対1のエンジニアリング効率の向上をチームが実現する上で、どちらもきわめて重要であることを、私たちは今も実感しています。その2つとは、SREとプロダクト開発者に一貫した採用とスキルの基準を設けるという決定と、それでいてSRE組織をエンジニアリング部門とは別にしておくという決定です。この利点の一部は、SREチームが焦点と優先順位を維持できることから来ています。機能のニーズは四半期ごとに（ときにはそれよりも頻繁に）変わることが多いのに対し、SREチームは、信頼性と機能開発の速度の最適化に集中し続け、そこに個人としても力を注ぎ続けられます。もう1つの利点は、SREが定期的にチームを離れてGoogleのソフトウェアエンジニアリングのほかの部門に異動し、SREでの経験と文化の両方を持ち込むことです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Finally, the first edition of _Site Reliability Engineering_ opened with "It is a truth universally acknowledged that systems do not run themselves." Part of what is so exciting about our current historical moment is that machine learning is becoming increasingly capable of doing, or automating, ever more of the manual production toil that SREs still tend to. The opportunities for ML to multiply the effectiveness of each SRE are legion, including AI agents looking through the codebase to find all the places where remote procedure calls do not include exponential backoff and fixing them; taking postmortem action items and looking for similar patterns or latent booby traps throughout the entire codebase, not just the system being reviewed; performing automated STPA risk analysis for _all_ systems, not just the handful we have cycles for now; and so much more. It is a heady time for SRE, and I look forward to our progress over the next decade with both excitement and optimism. -->
<!-- === -->
<!-- AI: 最後に、『_Site Reliability Engineering_』第1版は、「システムが自力で稼働することはないというのは、誰もが認める事実である」という言葉で始まっている。現在のこの歴史的瞬間がこれほどエキサイティングである理由の一つは、機械学習が、 SREが依然として担いがちな手作業による生産業務の負担を、ますます多く処理したり自動化したりできるようになりつつある点にある。 MLが各SREの有効性を飛躍的に高める機会は数え切れないほどある。例えば、AIエージェントがコードベースを精査して、リモートプロシージャコールに指数関数的バックオフが含まれていない箇所をすべて発見し、修正すること；事後分析のアクションアイテムをもとに、レビュー対象のシステムだけでなくコードベース全体で類似のパターンや潜在的な落とし穴を探し出すこと；現在リソースを割けるごく一部のシステムだけでなく、 __すべての__システムに対して自動化されたSTPAリスク分析を実行すること；その他にも数え切れないほどの可能性がある。SREにとって刺激的な時代であり、私は今後10年間の進展を、興奮と楽観の両方を抱いて楽しみにしている。 -->
<!-- === -->
最後に、初版の『SRE サイトリライアビリティエンジニアリング』は、「システムが自力で稼働することはないというのは、誰もが認める事実である」という一文で始まっていました。現在のこの歴史的な瞬間がこれほどエキサイティングである理由の1つは、SREが今も担いがちなプロダクション環境での手作業のトイルのますます多くを、機械学習がこなしたり、自動化したりできるようになりつつあることです。MLがSRE一人ひとりの効果を何倍にも高める機会は、数え切れないほどあります。たとえば、AIエージェントがコードベースを精査して、リモートプロシージャコールに指数バックオフが含まれていない箇所をすべて発見し、修正できます。ポストモーテムのアクションアイテムを元に、レビュー対象のシステムだけでなくコードベース全体から、似たパターンや潜在的な落とし穴を探すこともできます。今手が回っている一握りのシステムだけでなく、「すべての」システムに対して、自動化されたSTPAのリスク分析を行うこともできます。ほかにも、まだまだあります。SREにとって刺激的な時代です。私は、これからの10年の私たちの進歩を、興奮と楽観の両方を抱きながら楽しみにしています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Benjamin Treynor Sloss -->
<!-- === -->
<!-- AI: ベンジャミン・トレイナー・スロス -->
<!-- === -->
Benjamin Treynor Sloss
<!-- >>> -->
