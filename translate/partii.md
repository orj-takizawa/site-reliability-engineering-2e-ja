<a id="partii"></a>
<!-- <<< -->
<!-- EN: = Sociotechnical Foundations -->
<!-- === -->
<!-- AI: = 社会技術的基礎 -->
<!-- === -->
# 社会技術的基盤
<!-- >>> -->


<!-- <<< -->
<!-- EN: While the technical tools, automation, and practices of SRE are highly visible, their effectiveness relies entirely on the humans who build, operate, and organize around them.footnote:[Ranga Ramanujam and Karlene H. Roberts, _Organizing for Reliability_ (Stanford University Press, 2018).] This section explores the people, teams, and cultures that make SRE possible, providing a blueprint for building and sustaining a healthy SRE organization. -->
<!-- === -->
<!-- AI: SREの技術的ツール、自動化、および実践手法は極めて目立つ存在だが、その有効性は、それらを構築し、運用し、組織化する人間に完全に依存している。footnote:[Ranga Ramanujam および Karlene H. Roberts、『_信頼性を実現するための組織_』（スタンフォード大学出版局、2018年）。] このセクションでは、SREを可能にする人々、チーム、文化について探求し、健全なSRE組織を構築・維持するための青写真を提供する。 -->
<!-- === -->
SREの技術的なツール、自動化、プラクティスはきわめて目立ちますが、その効果は、それらを構築し、運用し、それらを中心に組織化する人間に完全に依存しています。[^1] この部では、SREを可能にする人、チーム、文化を探り、健全なSRE組織を構築し、維持していくための青写真を示します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We begin with <<ch04>>. This chapter emphasizes that organizational culture is the foundation of long-term SRE success. Drawing on research from DORA and the Westrum organizational typology, it explores the elements of a generative, reliability-focused culture—such as psychological safety, blamelessness, and a data-driven mindset. It also provides practical advice on how to foster behaviors that shift organizational culture away from silos and reactive firefighting to a healthier state. -->
<!-- === -->
<!-- AI: <<ch04,まずは第4章「SREの文化的コンテキスト」>>から始める<<ch04,。>>この章では、組織文化こそがSREの長期的な成功の基盤であることを強調している。 DORAやウェストラムの組織類型論に基づく研究を参考に、心理的安全性、非難しない姿勢、データ駆動型のマインドセットなど、創造的で信頼性に焦点を当てた文化の要素を探求する。また、組織文化をサイロ化や事後対応的な火消しから、より健全な状態へと転換させるための振る舞いを育む方法について、実践的なアドバイスも提供する。 -->
<!-- === -->
まず [第4章「SREの文化的背景」](ch04.html#ch04) から始めます。この章では、組織文化こそが長期にわたるSREの成功の基盤であることを強調します。DORAの研究とWestrumの組織の類型を踏まえて、心理的安全性、非難のないこと、データ駆動型の考え方など、生成的で信頼性重視の文化の要素を探ります。また、組織文化を、サイロ化やリアクティブな火消しから、より健全な状態へと変えていく振る舞いを育てる方法について、実践的な助言も示します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: A healthy culture requires the right people. In <<ch05>>, we discuss how to attract and retain engineers with the T-shaped blend of broad system knowledge and deep technical expertise required for SRE. The chapter outlines Google’s approach to interviewing, the importance of hands-on training programs to build confidence, and how SREs can build long-term careers through continuous learning, initiative, and technical leadership. -->
<!-- === -->
<!-- AI: 健全な文化の要件は、適切な人材である。<<ch05,第5章「SREの採用、トレーニング、キャリア管理」>>では<<ch05,、>>SREに求められる幅広いシステム知識と深い技術的専門知識を兼ね備えた「T字型」のエンジニアをいかに惹きつけ、定着させるかについて論じる。この章では、Googleの面接アプローチ、信頼性を築くための実践的なトレーニングプログラムの重要性、そしてSREが継続的学習、主体性、技術的リーダーシップを通じて長期的なキャリアを築く方法について概説する。 -->
<!-- === -->
健全な文化には、適切な人材が必要です。[第5章「SREの採用・トレーニング・キャリア管理」](ch05.html#ch05) では、SREに求められる、幅広いシステムの知識と深い技術的な専門知識をT字型に兼ね備えたエンジニアを、どのように引きつけ、定着させるかについて論じます。この章では、Googleの面接へのアプローチ、自信を育てるための実践的なトレーニングプログラムの重要性、そしてSREが継続的な学び、主体性、技術的なリーダーシップを通じて長期的なキャリアを築く方法を概説します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: With the right people in place, they must be organized effectively. <<ch06>>, examines how lines of management and communication influence a team’s success. It discusses navigating the continuum between centralized and decentralized models, the design of individual SRE teams (including the balance of managers, tech leads, and program managers), and how maturity matrices can assess and guide an organization’s operational health as it scales. -->
<!-- === -->
<!-- AI: 適切な人材を確保したら、次は彼らを効果的に組織化する必要がある。 <<ch06,第6章「SREのための組織構造」では、>>管理ラインやコミュニケーションがチームの成功にどのように影響するかを検証する。中央集権型と分散型モデルの間の連続体をどうナビゲートするか、個々の SREチームの設計（マネージャー、テクニカルリード、プログラムマネージャーのバランスを含む）、そして成熟度マトリックスを用いて、組織の規模拡大に伴いその運用状態を評価・指導する方法について論じている。 -->
<!-- === -->
適切な人材がそろったら、その人たちを効果的に組織する必要があります。[第6章「SREの組織構造」](ch06.html#ch06) では、管理の系統とコミュニケーションの経路が、チームの成功にどのように影響するかを検討します。集中型から分散型までの連続的な幅の中での舵取り、個々のSREチームの設計（マネージャー、テックリード、プログラムマネージャーのバランスを含む）、そして組織が規模を拡大していくなかで、成熟度マトリックスがその組織の運用の健全性をどのように評価し、導けるかについて論じます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Finally, <<ch07>>, details how SRE teams interact with their product development partners. The chapter explores how SRE engagement models have evolved beyond a static, one-size-fits-all approach to operational support, ranging from embedded SREs to tools- and infrastructure-focused teams. It also describes Google’s evolution from a depth-first model focused on supporting a handful of services at a time to dynamic, outcome-focused engagements aligned with broader business goals. -->
<!-- === -->
<!-- AI: 最後に、<<ch07,第7章「SREの関与モデル」では、>>SREチームが製品開発パートナーとのやり取りをどのように行うかを詳述している。この章では、SREの関与モデルが、静的で画一的な運用サポートのアプローチから、組み込み型SREからツールやインフラに重点を置いたチームに至るまで、どのように進化してきたかを考察している。また、Googleが、一度に少数のサービスをサポートすることに重点を置いた「深さ優先モデル」から、より広範なビジネスゴールに沿った、動的で成果重視の関与へとどのように進化してきたかについても説明している。 -->
<!-- === -->
最後に、[第7章「SREのエンゲージメントモデル」](ch07.html#ch07) では、SREチームがプロダクト開発のパートナーとどのように関わるかを詳しく説明します。この章では、SREのエンゲージメントモデルが、運用支援への静的で画一的なアプローチを超えて、組み込み型のSREから、ツールやインフラストラクチャに重点を置いたチームまで、どのように進化してきたかを探ります。また、Googleが、一度に少数のサービスを支援することに重点を置いた深さ優先のモデルから、より広い事業目標に沿った、動的で成果重視のエンゲージメントへと、どのように進化してきたかも説明します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Together, these chapters provide the foundational framework for the human elements of SRE, setting the stage for the practical, operational work of building and maintaining resilient systems. -->
<!-- === -->
<!-- AI: これらの章は総合して、SREにおける人的要素のための基礎的なフレームワークを提供し、レジリエンスの高いシステムを構築・維持するという実践的かつ運用的な作業の土台を築く。 -->
<!-- === -->
これらの章は、全体として、SREの人的要素の基礎となるフレームワークを示し、弾力性のあるシステムを構築し維持するという、実践的な運用の作業の土台を築きます。
<!-- >>> -->


[^1]: Ranga Ramanujam and Karlene H. Roberts, *Organizing for Reliability* (Stanford University Press, 2018).


:::{toctree}
ch04.md
ch05.md
ch06.md
ch07.md
:::