<a id="partv"></a>
<!-- <<< -->
<!-- EN: = Resilient Products and Emergent Reliability -->
<!-- === -->
<!-- AI: = レジリエンスのある製品と創発的信頼性 -->
<!-- === -->
# レジリエンスのあるプロダクトと創発的信頼性
<!-- >>> -->


<!-- <<< -->
<!-- EN: While the previous sections focused on establishing healthy teams, maintaining situational awareness, and designing and building infrastructure, this section shifts to the ultimate goal: ensuring that the products we deliver can withstand the unexpected, and that reliability becomes an inherent, automatic property of the systems we build. Drawing heavily on the core philosophy that operations should be treated as a software engineering problem, this part emphasizes that designing for failure and building opinionated platforms are the keys to scaling services securely and efficiently. -->
<!-- === -->
<!-- AI: これまでのセクションでは、健全なチームの構築、状況認識の維持、そしてインフラの設計と構築に焦点を当ててきたが、このセクションでは最終目標へと話題を移す。それは、提供する製品が予期せぬ事態に耐えうることを保証し、信頼性が、私たちが構築するシステムの本質的かつ自動的な特性となるようにすることだ。運用をソフトウェアエンジニアリングの問題として扱うべきだという中核的な哲学を大いに踏まえ、このパートでは、失敗を想定した設計と、明確な方針を持ったプラットフォームの構築こそが、サービスを安全かつ効率的にスケールさせる鍵であることを強調する。 -->
<!-- === -->
これまでの部では、健全なチームの構築、状況認識の維持、インフラストラクチャの設計と構築に焦点を当ててきましたが、この部では、最終的な目標へと話を移します。それは、私たちが提供するプロダクトが予期しない事態に耐えられるようにすること、そして信頼性が、私たちが構築するシステムの本質的かつ自動的な特性になるようにすることです。運用はソフトウェアエンジニアリングの問題として扱うべきだという中核的な哲学を大いに踏まえて、この部では、障害を想定した設計と、明確な方針を持ったプラットフォームの構築こそが、サービスをセキュアかつ効率的にスケールさせる鍵であることを強調します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We begin with <<ch17>>. While a reliable service consistently meets its SLOs under normal conditions, a _resilient_ service is deliberately built to survive and recover from severe, unanticipated adverse conditions. This chapter provides a framework for proactive risk management and system architecture. It explores Google’s core resilience principles, emphasizing the necessity of isolating systems into independent failure domains, managing complex dependencies and fallbacks, and protecting against bad data through strict input validation. It also highlights the operational importance of having generic mitigations readily available—such as traffic drains, version rollbacks, capacity upsizing, and graceful degradation—which equip responders with safe, immediate actions to stabilize an overloaded or failing system without needing to deeply understand the root cause first. -->
<!-- === -->
<!-- AI: <<ch17,まずは第17章「レジリエンスを考慮した設計」>>から始める<<ch17,。>>信頼性の高いサービスは通常の条件下で一貫してSLOを達成するが、__レジリエントな__サービスは、深刻で予期せぬ悪条件に耐え、そこから回復できるよう意図的に構築されている。この章では、予防的な危険性管理とシステムアーキテクチャのためのフレームワークを提供する。Googleのレジリエンスに関する中核的な原則を探求し、システムを独立した失敗ドメインに分離すること、複雑な依存関係やフォールバックを管理すること、そして厳格な入力検証を通じて不正なデータから保護することの必要性を強調している。また、トラフィック・ドレイン、バージョンのロールバック、キャパシティの増強、グレースフル・デグラデーションといった汎用的な緩和策を即座に利用できるようにしておくことの運用上の重要性を強調している。これにより、対応担当者は、まず根本原因を深く理解する必要なく、オーバーロード状態や障害発生中のシステムの安定性を確保するための安全かつ即時の措置を講じることができる。 -->
<!-- === -->
まず [第17章「レジリエンスを考慮した設計」](ch17.html#ch17) から始めます。信頼性の高いサービスは、通常の条件下で一貫してSLOを満たしますが、「レジリエンスのある」サービスは、深刻で予期しない悪条件に耐え、そこから回復できるように、意図的に構築されています。この章では、プロアクティブなリスク管理とシステムアーキテクチャのためのフレームワークを示します。Googleのレジリエンスの中核となる原則を探り、システムを独立した障害ドメインに分離すること、複雑な依存関係とフォールバックを管理すること、厳格な入力の検証によって不正なデータから保護することが必要であると強調します。また、トラフィックのドレイン、バージョンのロールバック、キャパシティの増強、グレースフルデグラデーションといった汎用的な緩和策をすぐに利用できるようにしておくことの、運用上の重要性も取り上げます。こうした緩和策があれば、対応者は、まず根本原因を深く理解しなくても、過負荷になったシステムや障害が発生しているシステムを安定させるための、安全ですぐに実行できる手段を手にできます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Building on these architectural principles, <<ch18>>, details how organizations can scale these best practices. Rather than relying on human gatekeepers, manual reviews, and written policies to ensure reliability, SRE teams build and maintain opinionated production platforms that act as a unified abstraction layer for infrastructure. By providing developers with golden paths—standardized workflows that come with integrated monitoring, safe deployment pipelines, and security guardrails baked in—platforms significantly reduce cognitive load and prevent engineers from reinventing the wheel. This chapter introduces the concept of moving complex reliability capabilities out of individual applications and instead embedding them directly into the shared platform. Ultimately, this approach leads to emergent reliability, ensuring that new systems are reliable, compliant, and secure by default, allowing the business to maximize feature velocity without sacrificing operational stability. -->
<!-- === -->
<!-- AI: これらのアーキテクチャの原則に基づき、<<ch18,第18章「SREにおけるプラットフォームエンジニアリング」では、>>組織がこれらのベストプラクティスをどのようにスケールさせられるかを詳述している。 SREチームは、信頼性を確保するために人間のゲートキーパーや手動によるレビュー、文書化されたポリシーに依存するのではなく、インフラストラクチャの統一された抽象化レイヤーとして機能する、明確な方針を持った本番環境プラットフォームを構築・維持する。開発者に「ゴールデンパス」——統合された監視、安全なデプロイパイプライン、組み込まれたセキュリティガードレールを備えた標準化されたワークフロー——を提供することで、プラットフォームは認知的負荷を大幅に軽減し、エンジニアが「車輪の再発明」をするのを防ぐ。この章では、複雑な信頼性機能を個々のアプリケーションから切り離し、代わりに共有プラットフォームに直接組み込むという概念を紹介する。最終的に、このアプローチは「創発的信頼性」をもたらし、新しいシステムがデフォルトで信頼性が高く、コンプライアンスに準拠し、セキュリティが高いことを保証する。これにより、ビジネスは運用の安定性を犠牲にすることなく、機能開発のスピードを最大化できる。 -->
<!-- === -->
これらのアーキテクチャの原則を踏まえて、[第18章「SREにおけるプラットフォームエンジニアリング」](ch18.html#ch18) では、組織がこれらのベストプラクティスをどのようにスケールさせられるかを詳しく説明します。SREチームは、信頼性を確保するために、人間のゲートキーパー、人手によるレビュー、文書化されたポリシーに依存するのではなく、インフラストラクチャの統一された抽象化レイヤーとして機能する、明確な方針を持ったプロダクション環境のプラットフォームを構築し、維持します。プラットフォームは、開発者にゴールデンパス（統合されたモニタリング、安全なデプロイパイプライン、セキュリティのガードレールがあらかじめ組み込まれた、標準化されたワークフロー）を提供することで、認知負荷を大幅に軽減し、エンジニアが車輪を再発明するのを防ぎます。この章では、複雑な信頼性の機能を個々のアプリケーションから切り離し、代わりに共有のプラットフォームに直接組み込むという考え方を紹介します。最終的に、このアプローチは創発的信頼性につながり、新しいシステムが最初から信頼でき、コンプライアンスを満たし、セキュアであるようにします。これにより、事業は運用の安定性を犠牲にすることなく、機能開発の速度を最大化できます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: In addition to the material in this part, Google’s SRE website, https://sre.google[_sre.google_], offers a wealth of resources for building resilient products. -->
<!-- === -->
<!-- AI: このパートの内容に加え、GoogleのSRE Webサイト、 https://sre.google[_sre.Google_]には、レジリエンスの高い製品を構築するための豊富なリソースが提供されている。 -->
<!-- === -->
この部の内容に加えて、GoogleのSREのWebサイト [*sre.google*](https://sre.google) にも、レジリエンスのあるプロダクトを構築するための豊富な資料があります。
<!-- >>> -->

:::{toctree}
ch17.md
ch18.md
:::