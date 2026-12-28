<a id="partiv"></a>
<!-- <<< -->
<!-- EN: = Infrastructure Design -->
<!-- === -->
<!-- AI: = インフラの設計 -->
<!-- === -->
# インフラストラクチャの設計
<!-- >>> -->


<!-- <<< -->
<!-- EN: This section explores how SREs build and maintain the foundational environments in which services operate. Rather than treating infrastructure as a static set of resources, SRE applies a software engineering mindset to design environments that are inherently robust, scalable, and efficient. -->
<!-- === -->
<!-- AI: このセクションでは、SREがサービスの稼働基盤となる環境をどのように構築・維持しているかを解説する。SREは、インフラを静的なリソースの集合体として扱うのではなく、ソフトウェアエンジニアリングの考え方を適用し、本質的に堅牢で、拡張性があり効率的な環境を設計する。 -->
<!-- === -->
この部では、サービスの稼働基盤となる環境を、SREがどのように構築し、維持しているかを探ります。SREは、インフラストラクチャを静的なリソースの集合として扱うのではなく、ソフトウェアエンジニアリングの考え方を適用して、本質的に堅牢で、スケーラブルで、効率的な環境を設計します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We begin with <<ch13>>. A core tenet of SRE is that we should engineer our systems rather than just operate them, using automation to save time, ensure consistency, and achieve sublinear scaling. This chapter explores that idea, along with when _not_ to automate. It discusses the ironies of automation, warning against the deskilling of operators and the creation of new, more complex maintenance work, and provides a framework for incremental automation and systematic toil reduction to keep engineering workloads sustainable. -->
<!-- === -->
<!-- AI: <<ch13,まずは第13章「自動化とツール」>>から始める<<ch13,。>>SREの中核となる理念は、システムを単に運用するだけでなく、エンジニアリングすべきだということだ。自動化を活用して時間を節約し、一貫性を確保し、線形以下のスケーリングを実現するのだ。この章では、その考え方を掘り下げるとともに、自動化__すべきでない__場合についても考察する。自動化に伴う皮肉な側面について論じ、運用担当者のスキル低下や、より複雑な新たなメンテナンス作業の発生に対する警告を行い、エンジニアリングのワークロードを持続可能な状態に保つための段階的な自動化と体系的な雑務削減のフレームワークを提供する。 -->
<!-- === -->
まず [第13章「自動化とツール群」](ch13.html#ch13) から始めます。SREの中核となる信条は、システムを単に運用するのではなく、エンジニアリングすべきだというものです。自動化を活用して、時間を節約し、一貫性を確保し、サブリニアなスケーリングを実現します。この章では、その考え方とともに、自動化「すべきでない」のはどのようなときかも探ります。自動化の皮肉について論じ、運用担当者のスキルの低下と、新たな、より複雑なメンテナンス作業が生まれることに警鐘を鳴らし、エンジニアリングの作業負荷を持続可能に保つための、段階的な自動化と体系的なトイル削減のフレームワークを示します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Next, <<ch14>>, examines how we build confidence in our systems. It goes beyond the traditional hierarchy of unit, integration, and system tests, exploring advanced techniques such as fault injection testing (chaos engineering) to proactively introduce failures and observe system resilience. The chapter also details using formal methods to mathematically verify system behaviors and catch complex design flaws before they reach production. -->
<!-- === -->
<!-- AI: 続いて、<<ch14,第14章「テスト」では、>>システムに対する信頼性をどのように構築するかを検証する。本章では、ユニットテスト、統合テスト、システムテストという従来の階層構造にとどまらず、障害注入テスト（カオスエンジニアリング）などの高度なテクニックを探求し、積極的に失敗を発生させてシステムのレジリエンスを観察する。また、形式手法を用いてシステムの振る舞いを数学的に検証し、複雑な設計上の欠陥が本番システムに到達する前に発見する方法についても詳述する。 -->
<!-- === -->
次に、[第14章「テスト」](ch14.html#ch14) では、システムに対する確信をどのように高めるかを検討します。ユニットテスト、結合テスト、システムテストという従来の階層を超えて、フォールトインジェクションテスト（カオスエンジニアリング）のような高度な手法を探ります。これは、プロアクティブに障害を発生させて、システムの弾力性を観察するものです。また、形式手法を用いて、システムの振る舞いを数学的に検証し、複雑な設計上の欠陥を本番環境に到達する前に発見する方法も詳しく説明します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: In <<ch15>>, we examine the delicate balancing act between predicting user demand and managing resource supply. This chapter explores how to achieve capacity efficiency by provisioning for the peak of sums rather than the sum of peaks across diverse workloads. It also provides strategies for building crumple zones into your infrastructure through capacity isolation and traffic management techniques such as criticality-based load shedding, making sure that your most important traffic survives when demand outstrips supply. -->
<!-- === -->
<!-- AI: <<ch15,第15章「キャパシティプランニング」>>では<<ch15,、>> ユーザ需要の予測とリソース供給の管理との間の微妙なバランスについて考察する。この章では、多様なワークロードにわたるピークの合計ではなく、ピークの合計値に対してリソースを割り当てることで、キャパシティ効率性を実現する方法を解説する。また、キャパシティの分離や、重要度に基づく負荷制限といったトラフィック管理テクニックを通じて、インフラに「クランプルゾーン」を組み込むための戦略も提示し、需要が供給を上回った場合でも、最も重要なトラフィックが確実に維持されるようにする。 -->
<!-- === -->
[第15章「キャパシティプランニング」](ch15.html#ch15) では、ユーザーの需要の予測と、リソースの供給の管理とのあいだの、微妙なバランスの取り方を検討します。この章では、多様なワークロードについて、ピークの合計ではなく、合計のピークに合わせてプロビジョニングすることで、キャパシティの効率を実現する方法を探ります。また、キャパシティの分離や、重要度に基づくロードシェディングのようなトラフィック管理の手法によって、インフラストラクチャにクランプルゾーンを組み込む戦略を示し、需要が供給を上回ったときにも、最も重要なトラフィックが確実に維持されるようにします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Unlike other system failures, data loss is often permanent and carries immense reputational and legal risks. <<ch16>>, introduces the hierarchy of data needs, modeled on Maslow’s hierarchy of needs, which prioritizes data integrity, security, availability, and efficiency. It emphasizes that backup strategies must be driven strictly by business-defined SLOs and reminds us that taking backups is meaningless if you aren’t regularly and automatically testing your restores. -->
<!-- === -->
<!-- AI: 他のシステム失敗とは異なり、データ損失は多くの場合、取り返しのつかないものであり、多大な評判リスクや法的リスクを伴う。<<ch16,第16章「データ管理」では、>> マズローの欲求階層説をモデルにしたデータ要件の階層を紹介しており、データ整合性、セキュリティ、可用性、効率性を優先順位付けしている。ここでは、バックアップ戦略はビジネスで定義されたSLOに厳密に基づいて策定されなければならないことを強調し、復元テストを定期的かつ自動的に行わなければ、バックアップを取る意味がないことを改めて指摘している。 -->
<!-- === -->
ほかのシステムの障害とは異なり、データ損失は多くの場合、取り返しのつかないものであり、多大な評判リスクや法的リスクを伴います。[第16章「データ管理」](ch16.html#ch16) では、マズローの欲求階層説をモデルにした、データのニーズの階層を紹介します。この階層は、データの完全性、セキュリティ、可用性、効率に優先順位を付けるものです。そして、バックアップの戦略は、事業が定義したSLOに厳密に基づいて決めなければならないことを強調し、リストアを定期的かつ自動的にテストしていなければ、バックアップを取っても意味がないことを改めて示します。
<!-- >>> -->

:::{toctree}
ch13.md
ch14.md
ch15.md
ch16.md
:::