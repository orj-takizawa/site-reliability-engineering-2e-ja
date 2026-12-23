<a id="partiii"></a>
<!-- <<< -->
<!-- EN: = Situational Awareness and Continuous Preparedness -->
<!-- === -->
<!-- AI: = 状況認識と継続的な準備態勢 -->
<!-- === -->
# 状況認識と継続的備え
<!-- >>> -->


<!-- <<< -->
<!-- EN: This section shifts our focus from SRE culture and organizing principles to the operational realities of running reliable services. It explores how teams build deep visibility into their systems and establish and evolve practices for managing and learning from inevitable failures. -->
<!-- === -->
<!-- AI: このセクションでは、SREの文化や組織の原則から、信頼性の高いサービスを運用する上での現実的な課題へと焦点を移す。ここでは、チームがシステムに対する深い可視性をどのように構築し、避けられない失敗を管理し、そこから学ぶための実践を確立・進化させていくかを探る。 -->
<!-- === -->
この部では、焦点を、SREの文化と組織づくりの原則から、信頼性の高いサービスを運用する上での現実へと移します。チームが、自分たちのシステムに対する深い可視性をどのように築き、避けられない障害を管理し、そこから学ぶためのプラクティスをどのように確立し、進化させていくかを探ります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: The foundation of situational awareness is understanding what "broken" actually means. In <<ch08>>, we update the SLO framework provided in the first edition of this book. This chapter moves beyond SLO basics to describe advanced implementations, such as defining SLOs based on CUJs, handling per-customer SLOs in business-to-business (B2B) environments, and the importance of gathering client-side telemetry. -->
<!-- === -->
<!-- AI: 状況認識の基礎は、「故障」が実際に何を意味するのかを理解することにある。<<ch08,第8章「サービスレベル目標（SLO）」>>では<<ch08,、>>本書初版で提示したSLO フレームワークを更新する。この章では、 SLOの基礎を超え、CUJに基づくSLOの定義、 B2B（企業間取引）環境における顧客ごとのSLOの取り扱い、クライアント側のテレメトリを収集することの重要性など、高度な実装について解説する。 -->
<!-- === -->
状況認識の基礎は、「壊れている」とは実際に何を意味するのかを理解することです。[第8章「サービスレベル目標」](ch08.html#ch08) では、本書の初版で示したSLOのフレームワークを更新します。この章では、SLOの基本の先に進み、CUJに基づくSLOの定義、企業間取引（B2B）の環境での顧客ごとのSLOの扱い、クライアント側のテレメトリーを収集することの重要性など、高度な実装について説明します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: With reliability targets established, teams need the right telemetry to see if they are meeting those targets. <<ch09>>, details the industry shift from traditional metrics-focused monitoring to comprehensive observability. It explores how integrating time-series data, logs, traces, and continuous profiling helps manage the exponential complexity of microservices, as well as how intelligent alerting, machine learning, and dynamically generated dashboards can reduce toil and speed up time to mitigation. -->
<!-- === -->
<!-- AI: 信頼性の目標が設定されたら、チームはそれらの目標を達成できているかどうかを確認するために、適切なテレメトリを必要とする。<<ch09,第9章「可観測性とモニタリング」では、>> 従来のメトリック中心の監視から包括的な可観測性への業界の移行について詳述する。時系列データ、ログ、トレース、継続的プロファイリングを統合することで、マイクロサービスの指数関数的に増大する複雑さをいかに管理できるか、またインテリジェントなアラート、機械学習、動的に生成されるダッシュボードがいかにして作業負荷を軽減し、問題解決までの時間を短縮できるかを探求する。 -->
<!-- === -->
信頼性の目標を設定したら、チームには、その目標を満たしているかどうかを確認するための適切なテレメトリーが必要です。[第9章「オブザーバビリティとモニタリング」](ch09.html#ch09) では、従来のメトリクス中心のモニタリングから、包括的なオブザーバビリティへの業界の移行を詳しく説明します。時系列データ、ログ、トレース、継続的プロファイリングを統合することが、マイクロサービスの指数関数的な複雑さを管理するのにどのように役立つか、そしてインテリジェントなアラート、機械学習、動的に生成されるダッシュボードが、どのようにトイルを削減し、緩和までの時間を短縮できるかを探ります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: When preventative measures fail and alerts fire, human responders must take control. <<ch10>>, describes how to structure sustainable on-call rotations and organize effective incident response. It emphasizes that successful incident management relies not just on technical expertise but on clear coordination roles, structured triage, and effective communication and collaboration. We also touch on how AI is evolving the incident response space. -->
<!-- === -->
<!-- AI: 予防措置が失敗し、アラートが発動した際には、人間の対応者が主導権を握らなければならない。<<ch10,第10章「インシデント管理とオンコール」では、>> 持続可能なオンコール当番体制の構築方法や<<ch10,、>>効果的なインシデント対応の組織化について解説する。ここでは、インシデント管理の成功は技術的な専門知識だけでなく、明確な調整役割、体系的なトリアージ、そして効果的なコミュニケーションとコラボレーションに依存していることを強調している。また、AIがインシデント対応のスペースをどのように進化させているかについても触れている。 -->
<!-- === -->
予防策が失敗し、アラートが発報したときには、人間の対応者が主導権を握らなければなりません。[第10章「インシデント管理とオンコール」](ch10.html#ch10) では、持続可能なオンコールローテーションをどのように組み立て、効果的なインシデント対応をどのように組織するかを説明します。この章では、インシデント管理の成功が、技術的な専門知識だけでなく、明確な調整の役割、体系的なトリアージ、効果的なコミュニケーションとコラボレーションに依存していることを強調します。また、AIがインシデント対応の領域をどのように進化させているかにも触れます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Incident response does not end when the system recovers; outages are learning opportunities. <<ch11>>, revisits core SRE tenets of blameless postmortems and psychological safety, while discussing how these practices have matured over the last decade. It covers topics such as deeper sociotechnical system analysis, customer-centric reviews, and layered assessments that ensure lessons are shared widely across the organization rather than siloed within individual teams. -->
<!-- === -->
<!-- AI: インシデント対応は、システムが復旧した時点で終わるわけではない。サービス停止は学びの機会である。<<ch11,第11章「インシデントからの学び」では、>>SREの中核をなす「非難しない事後検証」と「心理的安全性」という原則に立ち返りつつ、過去10年間でこれらの実践がどのように成熟してきたかを論じている。ここでは、より深い社会技術システムの分析、顧客中心のレビュー、そして教訓が個々のチーム内に閉じ込められることなく組織全体で広く共有されることを保証する多層的な評価といったトピックを扱っている。 -->
<!-- === -->
インシデント対応は、システムが復旧した時点で終わるわけではありません。サービス障害は学びの機会です。[第11章「インシデントからの学び」](ch11.html#ch11) では、非難のないポストモーテムと心理的安全性という、SREの中核となる信条に立ち返りつつ、この10年でこれらのプラクティスがどのように成熟してきたかを論じます。より深い社会技術的システムの分析、顧客中心のレビュー、教訓が個々のチームの中に閉じ込められず、組織全体で広く共有されるようにする多層的な評価といったトピックを扱います。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Finally, <<ch12>>, challenges the software industry’s traditional reliance on linear root cause analyses and chains of events. This chapter explains how to use Causal Analysis based on Systems Theory (CAST) for retrospective learning, and System-Theoretic Process Analysis (STPA) to proactively identify and eliminate design flaws before an incident occurs. By moving from reactive firefighting to proactive safety engineering, organizations can design systems that safely constrain behaviors and prevent complex failures. -->
<!-- === -->
<!-- AI: 最後に、<<ch12,第12章「STPAとCASTを用いたSREのための安全工学」では、>> ソフトウェア業界が従来、直線的な根本原因分析や事象の連鎖に依存してきた慣行に疑問を投げかける。この章では、事後学習のためにシステム理論に基づく因果分析（CAST）をどのように活用するか、およびシステム理論に基づくプロセス分析（STPA）を用いて、インシデントが発生する前に設計上の欠陥を積極的に特定・排除する方法を解説している。事後対応的な「消火活動」から予防的な安全工学へと移行することで、組織は振る舞いを安全に制約し、複雑な失敗を未然に防ぐシステムを設計できるようになる。 -->
<!-- === -->
最後に、[第12章「STPAとCASTによるSREのための安全工学」](ch12.html#ch12) では、ソフトウェア業界が従来、直線的な根本原因分析と事象の連鎖に依存してきたことに疑問を投げかけます。この章では、振り返りによる学びのためにシステム理論に基づく因果分析（CAST）を、インシデントが発生する前に設計上の欠陥をプロアクティブに特定して排除するためにシステム理論的プロセス分析（STPA）を、どのように活用するかを説明します。リアクティブな火消しから、プロアクティブな安全工学へと移行することで、組織は、振る舞いを安全に制約し、複雑な障害を未然に防ぐシステムを設計できます。
<!-- >>> -->

:::{toctree}
ch08.md
ch09.md
ch10.md
ch11.md
ch12.md
:::