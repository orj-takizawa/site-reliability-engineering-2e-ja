<a id="appd"></a>
<!-- <<< -->
<!-- EN: == SRE Team Charter Team Example -->
<!-- === -->
<!-- AI: == SRE チーム憲章の例 -->
<!-- === -->
# 付録C SREチーム憲章の例
<!-- >>> -->


<a id="appn_organizational_structures_appendix_charter_x3_gshoe_sre_charter"></a>
<!-- <<< -->
<!-- EN: === gShoe SRE Charter -->
<!-- === -->
<!-- AI: === gShoe SRE 憲章 -->
<!-- === -->
## gShoeのSRE憲章
<!-- >>> -->


<!-- <<< -->
<!-- EN: Status: Approved + -->
<!-- EN: Author(s): westley + -->
<!-- EN: Last updated: 2023-10-09 + -->
<!-- EN: Reviewer(s): inigo + -->
<!-- EN: Approver: humperdinck -->
<!-- === -->
<!-- AI: ステータス：承認済み + -->
<!-- AI: 作成者：westley + -->
<!-- AI: 最終更新日：2023-10-09 + -->
<!-- AI: レビュー担当者：inigo + -->
<!-- AI: 承認者：humperdinck -->
<!-- === -->
ステータス：承認済み\
作成者：westley\
最終更新日：2023-10-09\
レビュアー：inigo\
承認者：humperdinck
<!-- >>> -->


<a id="appn_organizational_structures_appendix_charter_x3_mission"></a>
<!-- <<< -->
<!-- EN: ==== Mission -->
<!-- === -->
<!-- AI: ==== ミッション -->
<!-- === -->
### ミッション
<!-- >>> -->


<!-- <<< -->
<!-- EN: Make the gShoe ecosystem reliable, resilient, scalable, and fast to market. -->
<!-- === -->
<!-- AI: gShoeエコシステムを、信頼性が高く、レジリエンスがあり、拡張性があり、かつ迅速に市場投入できるようにする。 -->
<!-- === -->
gShoeのエコシステムを、信頼性が高く、弾力性があり、スケーラブルで、市場投入の速いものにします。
<!-- >>> -->


<a id="appn_organizational_structures_appendix_charter_x3_scope"></a>
<!-- <<< -->
<!-- EN: ==== Scope -->
<!-- === -->
<!-- AI: ==== 範囲 -->
<!-- === -->
### 範囲
<!-- >>> -->


<!-- <<< -->
<!-- EN: gShoe SRE provides production expertise to the gShoe flagship product and the wider wearables product area by engaging with product development throughout the product lifecycle: design, implementation, productionization, launch, maintenance, and deprecation. -->
<!-- === -->
<!-- AI: gShoe SREは、gShoeの主力製品およびより広範なウェアラブル製品分野に対し、製品ライフサイクル全体（設計、実装、本番環境への移行、リリース、メンテナンス、および廃止）を通じて製品開発に関与することで、本番環境運用に関する専門知識を提供する。 -->
<!-- === -->
gShoe SREは、設計、実装、プロダクション環境への移行、ローンチ、メンテナンス、廃止というプロダクトライフサイクル全体を通じてプロダクト開発に関与することで、gShoeの主力プロダクトと、より広いウェアラブルプロダクトの領域に、プロダクション環境の専門知識を提供します。
<!-- >>> -->


<a id="appn_organizational_structures_appendix_charter_x3_services"></a>
<!-- <<< -->
<!-- EN: ==== Services -->
<!-- === -->
<!-- AI: ==== サービス -->
<!-- === -->
### サービス
<!-- >>> -->


<!-- <<< -->
<!-- EN: * gShoe (the main product): SRE provides deep engagement and on-call support for the entire server-side stack and is responsible for client-side SLO measurement. -->
<!-- EN: * Wearables backend infrastructure: SRE provides deep engagement and on-call support for the shared infrastructure (shared backend, databases, data processing pipelines). -->
<!-- EN: * Other wearable services: SRE provides consultation, production-related project work, and an IRT escalation rotation. -->
<!-- === -->
<!-- AI: * gShoe（主力製品）：SREはサーバ側スタック全体に対して綿密な関与とオンコールサポートを提供し、クライアントサイドのSLO 測定を担当する。 -->
<!-- AI: * ウェアラブル端末のバックエンドインフラ：SREは、共有インフラ（共有バックエンド、データベース、データ処理パイプライン）に対して、綿密な関与とオンコールサポートを提供する。 -->
<!-- AI: * その他のウェアラブルサービス：SREはコンサルティング、本番環境関連のプロジェクト業務、およびIRTエスカレーションのローテーションを提供する。 -->
<!-- === -->
-   gShoe（主力プロダクト）：SREは、サーバー側のスタック全体について、深いエンゲージメントとオンコールのサポートを提供し、クライアント側のSLOの計測を担当する。

-   ウェアラブルのバックエンドのインフラストラクチャ：SREは、共有のインフラストラクチャ（共有のバックエンド、データベース、データ処理パイプライン）について、深いエンゲージメントとオンコールのサポートを提供する。

-   その他のウェアラブルのサービス：SREは、コンサルティング、プロダクション環境に関わるプロジェクトの作業、IRTへのエスカレーションのローテーションを提供する。
<!-- >>> -->


<a id="appn_organizational_structures_appendix_charter_x3_success"></a>
<!-- <<< -->
<!-- EN: ==== Success -->
<!-- === -->
<!-- AI: ==== 成功 -->
<!-- === -->
### 成功
<!-- >>> -->


<!-- <<< -->
<!-- EN: * All critical user-facing services have 100% SLO coverage and SLO compliance for their most critical user journeys. -->
<!-- EN: * Org-wide toil is reduced by 50% compared to 2022. -->
<!-- EN: * All PA services run on the common production platform. -->
<!-- EN: * Time required for launch preparation is reduced from 3 months to 1 month. -->
<!-- EN: * Average resource utilization is at least 60% and the products can handle 5× load spikes gracefully for 1 hour. -->
<!-- EN: * SRE and dev partners have a shared team identity. -->
<!-- === -->
<!-- AI: * すべての重要なユーザ向けサービスにおいて、SLOのカバレッジが100％となり、最も重要なユーザージャーニーにおいてSLOが遵守される。 -->
<!-- AI: * 組織全体のルーチン作業は、2022年と比較して50％削減された。 -->
<!-- AI: * すべてのPAサービスが共通の本番プラットフォーム上で稼働している。 -->
<!-- AI: * リリース準備に必要な時間は3ヶ月から1ヶ月に短縮された。 -->
<!-- AI: * 平均リソース利用率は 60% 以上であり、製品は 1 時間にわたり 5 倍の負荷の急増にも問題なく対応できる。 -->
<!-- AI: * SREと開発パートナーは、共通のチームアイデンティティを共有している。 -->
<!-- === -->
-   ユーザーに直接関わる重要なサービスのすべてで、最も重要なユーザージャーニーについて、SLOのカバレッジが100%であり、SLOを満たしている。

-   組織全体のトイルが、2022年と比べて50%減っている。

-   PAのすべてのサービスが、共通のプロダクション環境のプラットフォームで動いている。

-   ローンチの準備にかかる時間が、3ヶ月から1ヶ月に短くなっている。

-   リソースの平均利用率が60%以上であり、プロダクトは5倍の負荷の急増を1時間、問題なくさばける。

-   SREと開発のパートナーが、チームとしてのアイデンティティを共有している。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ==== Values -->
<!-- === -->
<!-- AI: ==== 価値観 -->
<!-- === -->
### 価値観
<!-- >>> -->


<!-- <<< -->
<!-- EN: gShoe SRE believes that we’re running a marathon, not a sprint. We will: -->
<!-- === -->
<!-- AI: gShoe SREは、私たちが取り組んでいるのは短距離走ではなくマラソンだと考えている。私たちは以下を行う： -->
<!-- === -->
gShoe SREは、私たちが走っているのは短距離走ではなくマラソンだと考えています。私たちは、次のことを行います。
<!-- >>> -->


<!-- <<< -->
<!-- EN: * Walk a mile in our users' shoes. -->
<!-- EN: * Keep our eyes on the finish line and finish what we start. -->
<!-- EN: * Pick ourselves up when we stumble. -->
<!-- EN: * Cheer on our teammates and coworkers. -->
<!-- EN: * Take hydration breaks and sometimes detour to smell the roses. -->
<!-- === -->
<!-- AI: * ユーザの立場に立って考える。 -->
<!-- AI: * ゴールを見据え、始めたことは最後までやり遂げる。 -->
<!-- AI: * つまずいても立ち直る。 -->
<!-- AI: * チームメイトや同僚を応援する。 -->
<!-- AI: * 水分補給の休憩を取り、時には寄り道して、その場の喜びを味わう。 -->
<!-- === -->
-   ユーザーの靴を履いて、ユーザーの立場で歩く。

-   ゴールから目を離さず、始めたことは最後までやり遂げる。

-   つまずいたら、自分で立ち上がる。

-   チームメイトと同僚を応援する。

-   水分補給の休憩を取り、ときには寄り道して、その場の喜びを味わう。
<!-- >>> -->
