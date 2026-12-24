<a id="parti"></a>
<!-- <<< -->
<!-- EN: = SRE in Context -->
<!-- === -->
<!-- AI: = SRE のコンテキスト -->
<!-- === -->
# SREを取り巻く状況
<!-- >>> -->


<!-- <<< -->
<!-- EN: This section provides the foundational background for understanding Site Reliability Engineering (SRE) as it exists today. In the decade since the first edition of this book was published, SRE has evolved from a largely Google-specific methodology into a widespread, mature industry movement. This part of the book sets the stage by defining what modern SRE is, why it represents a strategic business investment, and how our production environments have fundamentally transformed. -->
<!-- === -->
<!-- AI: このセクションでは、現在のサイト信頼性エンジニアリング（SRE）を理解するための基礎的な背景を解説する。本書の初版が刊行されてから10年の間に、SREは主に Google特有の手法から、広く普及した成熟した業界の潮流へと進化した。本書のこのパートでは、現代のSREとは何か、なぜそれが戦略的なビジネス投資となるのか、そして本番環境がどのように根本的に変化したのかを定義することで、その基礎を築く。 -->
<!-- === -->
この部では、今日のサイトリライアビリティエンジニアリング（SRE）を理解するための基礎となる背景を示します。本書の初版が刊行されてからの10年で、SREは、主にGoogleに特有の方法論から、広く普及し、成熟した業界の潮流へと進化しました。本書のこの部では、現代のSREとは何か、なぜそれが戦略的な事業投資になるのか、そして私たちのプロダクション環境がどのように根本から変わったのかを明らかにすることで、土台を築きます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: In <<ch01>>, we break down the very name of the discipline—Site, Reliability, and Engineering—to explain how SREs apply a software engineering mindset to operational problems. We propose a modernized hierarchy of production health—which also serves as organizational framing for this book—that emphasizes psychological safety, continuous improvement, and emergent reliability as the true foundations of healthy production systems. -->
<!-- === -->
<!-- AI: <<ch01,第1章「導入部：私たちの活動とその理由のモデル化」>>では<<ch01,、>>この分野の名称そのもの―― Site、信頼性、Engineering――を分解し、SREが運用上の問題にソフトウェアエンジニアリングの考え方をどのように適用するかを説明する。我々は、健全な本番環境のための現代的な階層構造を提案する。これは本書の組織的なフレームとしても機能し、心理的安全性、継続的改善、そして創発的信頼性を、健全な本番システムの真の基盤として強調するものである。 -->
<!-- === -->
[第1章「導入：私たちの活動とその理由のモデル化」](ch01.html#ch01) では、この分野の名称そのもの（Site、Reliability、Engineering）を分解して、SREが運用上の問題にソフトウェアエンジニアリングの考え方をどのように適用するかを説明します。また、現代的なプロダクション環境の健全性の階層を提案します。この階層は本書の構成の枠組みにもなっており、心理的安全性、継続的改善、創発的信頼性を、健全なプロダクションシステムの真の基盤として重視するものです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: We then examine the business case for SRE in <<ch02>>. By treating operational management as a software problem rather than a human one, SRE enables sublinear staff scaling and balances feature velocity with system stability. This chapter explores how SRE practices deliver strategic financial value, align product and infrastructure teams, and mitigate the massive direct and opportunity costs of unreliable systems across organizations of all sizes. -->
<!-- === -->
<!-- AI: <<ch02,続いて第2章「信頼性の価値」>>では<<ch02,、>>SREのビジネス上のメリットを検証する<<ch02,。>> 運用管理を「人的な問題」ではなく「ソフトウェアの問題」として扱うことで、 SREは線形以下のスタッフスケーリングを可能にし、機能開発のスピードとシステムの安定性のバランスをとる。この章では、SREの実践がいかにして戦略的な財務的価値をもたらし、製品チームとインフラチームを連携させ、あらゆる規模の組織において信頼性の低いシステムがもたらす莫大な直接コストおよび機会損失を緩和するかを探る。 -->
<!-- === -->
続いて [第2章「信頼性の価値」](ch02.html#ch02) では、SREのビジネスケースを検討します。運用管理を人間の問題ではなくソフトウェアの問題として扱うことで、SREは人員のサブリニアなスケーリングを可能にし、機能開発の速度とシステムの安定性のバランスを取ります。この章では、SREのプラクティスが、どのように戦略的な財務上の価値をもたらし、プロダクトチームとインフラストラクチャチームの足並みをそろえ、あらゆる規模の組織で、信頼性の低いシステムがもたらす膨大な直接コストと機会コストを緩和するかを探ります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Finally, <<ch03>>, zooms out to examine the broader industry landscape. It explores how cloud computing, the architectural shift from virtual machines to workload-centric containers, and the rise of internal developer platforms have reshaped the baseline expectations for running modern software at scale. This chapter also highlights the transition from measuring reliability via infrastructure metrics to focusing on the actual user experience. It concludes with an overview of the Google production environment, to provide context for readers for references used throughout the book. -->
<!-- === -->
<!-- AI: 最後に、<<ch03,第3章「本番環境の動向」では、>>視野を広げてより広範な業界の全体像を考察する。クラウドコンピューティング、仮想マシンからワークロード中心のコンテナへのアーキテクチャの移行、そして社内開発者プラットフォームの台頭が、現代のソフトウェアを大規模に運用する上での基本的な期待値をどのように再定義したかを掘り下げる。また、この章では、インフラストラクチャのメトリックによる信頼性の測定から、実際のユーザ体験に焦点を当てることへの移行についても強調している。最後に、本書全体で参照されている資料のコンテキストを読者に理解してもらうため、Googleの本番環境の概要を紹介して締めくくっている。 -->
<!-- === -->
最後に、[第3章「プロダクション環境のトレンド」](ch03.html#ch03) では、視野を広げて、より広い業界の状況を検討します。クラウドコンピューティング、仮想マシンからワークロード中心のコンテナへのアーキテクチャの移行、社内開発者プラットフォームの台頭が、現代のソフトウェアを大規模に運用する上での基本的な期待をどのように作り変えたかを探ります。また、この章では、インフラストラクチャのメトリクスで信頼性を計測することから、実際のユーザー体験に焦点を当てることへの移行も取り上げます。章の終わりには、本書全体で出てくる言及の文脈を読者に示すために、Googleのプロダクション環境の概要を紹介します。
<!-- >>> -->

:::{toctree}
ch01.md
ch02.md
ch03.md
:::