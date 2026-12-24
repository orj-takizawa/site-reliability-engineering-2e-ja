<a id="appc"></a>
<!-- <<< -->
<!-- EN: == Example Production Meeting Minutes -->
<!-- === -->
<!-- AI: == 制作会議議事録の例 -->
<!-- === -->
# 付録D プロダクションミーティングの議事録の例
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Date:* 2015-10-21 + -->
<!-- EN: *Attendees:* agoogler, clarac, docbrown, jennifer, martym + -->
<!-- EN: *Announcements:* -->
<!-- === -->
<!-- AI: **日付：**2015年10月21日 + -->
<!-- AI: **出席者：**agoogler、clarac、docbrown、jennifer、martym + -->
<!-- AI: *お知らせ：* -->
<!-- === -->
**日付**：2015-10-21\
**出席者**：agoogler、clarac、docbrown、jennifer、martym\
**お知らせ：**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * Major outage (#465), blew through error budget -->
<!-- === -->
<!-- AI: * 大規模なサービス停止（#465）、エラーバジェットを大幅に超過した -->
<!-- === -->
-   大規模なサービス障害（#465）が発生し、エラーバジェットを大幅に超過した。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Previous Action Item Review* -->
<!-- === -->
<!-- AI: *前回のアクション項目の確認* -->
<!-- === -->
**前回のアクションアイテムの確認**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * Certify Goat Teleporter for use with cattle (bug 1011101) -->
<!-- EN: ** Nonlinearities in mass acceleration now predictable, should be able to target accurately in a few days. -->
<!-- === -->
<!-- AI: * Goat Teleporter を牛との併用向けに認定する（バグ 1011101） -->
<!-- AI: ** 質量加速度における非線形性が予測可能になった。数日中に正確にターゲット設定できるようになるはずだ。 -->
<!-- === -->
-   Goat Teleporterを牛にも使えるように認定する（バグ1011101）。

    -   質量加速の非線形性を予測できるようになったので、数日で正確に狙いを定められるはずだ。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Outage Review* -->
<!-- === -->
<!-- AI: *サービス停止の検討* -->
<!-- === -->
**サービス障害のレビュー**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * New Sonnet (outage 465) -->
<!-- EN: ** 1.21B queries lost due to cascading failure after interaction between latent bug (leaked file descriptor on searches with no results) + not having new sonnet in corpus + unprecedented & unexpected traffic volume -->
<!-- EN: ** File descriptor leak bug fixed (bug 5554825) and deployed to prod -->
<!-- EN: ** Looking into using flux capacitor for load balancing (bug 5554823) and using load shedding (bug 5554826) to prevent recurrence -->
<!-- EN: ** Annihilated availability error budget; pushes to prod frozen for 1 month unless docbrown can obtain exception on grounds that event was bizarre & unforeseeable (but consensus is that exception is unlikely) -->
<!-- === -->
<!-- AI: * 新しい Sonnet（障害 465） -->
<!-- AI: ** 潜在的なバグ（結果のない検索におけるファイルディスクリプタのリーク）と、コーパスに新しいソネットが含まれていないこと、さらに前例のない予期せぬトラフィック量の増加がやり取りによって発生したため、カスケード失敗が発生したため、12.1億件のクエリが失われた -->
<!-- AI: ** ファイルディスクリプタのリークバグを修正（バグ 5554825）し、本番環境にデプロイした -->
<!-- AI: ** 再発防止のため、負荷分散にフラックス・キャパシタの使用（バグ 5554823）および負荷制限（バグ 5554826）の導入を検討中 -->
<!-- AI: ** 可用性エラーバジェットをゼロにした。docbrownが「この事象は異常かつ予見不可能であった」という理由で例外措置を取得できない限り、本番環境へのデプロイは1 ヶ月間凍結される（ただし、例外措置が認められる可能性は低いというコンセンサスがある） -->
<!-- === -->
-   新しいソネット（サービス障害465）

    -   潜在的なバグ（結果が0件の検索でファイルディスクリプタがリークする）と、コーパスに新しいソネットがなかったことと、前例のない予想外のトラフィック量が相互に作用してカスケード障害が起き、12.1億件のクエリーが失われた。

    -   ファイルディスクリプタのリークのバグを修正し（バグ5554825）、プロダクション環境にデプロイした。

    -   再発を防ぐために、ロードバランスへの次元転移装置（flux capacitor）の利用（バグ5554823）と、ロードシェディングの利用（バグ5554826）を検討している。

    -   可用性のエラーバジェットを使い尽くしたので、今回の事象は異様で予見できなかったという理由でdocbrownが例外を得られない限り、プロダクション環境へのプッシュを1ヶ月凍結する（ただし、例外は認められそうにないという見方で一致している）。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Paging Events* -->
<!-- === -->
<!-- AI: *ページング事象* -->
<!-- === -->
**ページングのイベント**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * AnnotationConsistencyTooEventual: paged 5 times this week, likely due to cross-regional replication delay between Bigtables -->
<!-- EN: ** Investigation still ongoing, see bug 4821600 -->
<!-- EN: ** No fix expected soon, will raise acceptable consistency threshold to reduce unactionable alerts -->
<!-- === -->
<!-- AI: * AnnotationConsistencyTooEventual：今週5回ページングされた。原因は Bigtables間のリージョン横断レプリケーションの遅延である可能性が高い -->
<!-- AI: ** 調査は現在も継続中。バグ4821600を参照 -->
<!-- AI: ** 近いうちに修正される期待はないため、対応不能なアラートを減らすために許容可能な一貫性の閾値を引き上げる -->
<!-- === -->
-   AnnotationConsistencyTooEventual：Bigtable間のリージョンをまたぐレプリケーションの遅延が原因と見られる呼び出しが、今週5回発生した。

    -   調査はまだ続いている（バグ4821600を参照）。

    -   すぐには修正できる見込みがないので、アクション可能でないアラートを減らすために、許容する一貫性のしきい値を引き上げる。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Nonpaging Events* -->
<!-- === -->
<!-- AI: *ページング対象外のイベント* -->
<!-- === -->
**ページングしないイベント**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * None -->
<!-- === -->
<!-- AI: * なし -->
<!-- === -->
-   なし
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Toil Check* -->
<!-- === -->
<!-- AI: *稼働状況確認* -->
<!-- === -->
**トイルの確認**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * OK 5 pages this week -->
<!-- EN: * BAD 99 tickets this week -->
<!-- EN: ** Need to analyze what is causing this and what we can do about it -->
<!-- EN: * OK all pages and tickets were addressed within response and resolution time targets -->
<!-- === -->
<!-- AI: * OK：今週5ページ -->
<!-- AI: * 不良：今週99件のチケット -->
<!-- AI: ** 原因と対処法を分析する必要がある -->
<!-- AI: * OK すべてのページおよびチケットが、レスポンスおよび解決時間の目標値内に処理された -->
<!-- === -->
-   OK：今週の呼び出しは5件

-   NG：今週のチケットは99件

    -   何が原因で、それに対して何ができるかを分析する必要がある。

-   OK：すべての呼び出しとチケットに、応答時間と解決時間の目標の範囲内で対処した。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Monitoring Changes and/or Silences* -->
<!-- === -->
<!-- AI: *監視の変更および／または監視停止* -->
<!-- === -->
**モニタリングの変更やアラートのサイレンス**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * AnnotationConsistencyTooEventual, acceptable delay threshold raised from 60 s to 180 s, see bug 4821600; TODO (martym) -->
<!-- === -->
<!-- AI: * AnnotationConsistencyTooEventual、許容遅延閾値が 60秒から180秒に引き上げられた。バグ4821600を参照。TODO (martym) -->
<!-- === -->
-   AnnotationConsistencyTooEventual：許容する遅延のしきい値を60秒から180秒に引き上げ（バグ4821600を参照、TODO (martym)）
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Planned Production Changes* -->
<!-- === -->
<!-- AI: *計画された本番環境の変更* -->
<!-- === -->
**計画されたプロダクション環境の変更**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * USA-1 cluster going offline for maintenance between 2015-10-29 and 2015-11-02 -->
<!-- EN: ** No response required, traffic will automatically route to other clusters in region -->
<!-- === -->
<!-- AI: * USA-1クラスタは、2015-10-29から 2015-11-02にかけてメンテナンスのためオフラインになる -->
<!-- AI: ** レスポンスは不要。トラフィックは自動的に同リージョン内の他のクラスタにルーティングされる -->
<!-- === -->
-   USA-1クラスターを、2015-10-29から2015-11-02まで、メンテナンスのためにオフラインにする。

    -   トラフィックは同じリージョンのほかのクラスターに自動でルーティングされるので、対応は不要だ。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Key Service Metrics* -->
<!-- === -->
<!-- AI: *主要なサービスメトリック* -->
<!-- === -->
**主要なサービスのメトリクス**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * OK 99th percentile latency: 88 ms < 100 ms SLO target [trailing 30 days] -->
<!-- EN: * BAD availability: 86.95% < 99.99% SLO target [trailing 30 days] -->
<!-- === -->
<!-- AI: * OK 99パーセンタイルの遅延：88 ms < 100 msのSLO目標値 [直近30 日間] -->
<!-- AI: * BAD 可用性：86.95% < 99.99% SLO目標値 [直近30日間] -->
<!-- === -->
-   OK：P99のレイテンシーは88 ms < SLO目標の100 ms［直近30日間］

-   NG：可用性は86.95% < SLO目標の99.99%［直近30日間］
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Resources* -->
<!-- === -->
<!-- AI: *リソース* -->
<!-- === -->
**リソース**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * Borrowed resources to respond to sonnet++ incident, will spin down additional server instances and return resources next week -->
<!-- EN: * Utilization at 60% of CPU, 75% RAM, 44% disk (up from 40%, 70%, 40% last week) -->
<!-- === -->
<!-- AI: * sonnet++のインシデント対応のためにリソースを借用した。来週、追加のサーバインスタンスを停止し、リソースを返却する -->
<!-- AI: * 利用率はCPU 60%、RAM 75%、ディスク 44%（先週の40%、70%、40%から上昇） -->
<!-- === -->
-   sonnet++のインシデントに対応するためにリソースを借りたので、来週、追加したサーバーインスタンスを停止して、リソースを返す。

-   利用率はCPUが60%、RAMが75%、ディスクが44%（先週の40%、70%、40%から上昇）
<!-- >>> -->


<!-- <<< -->
<!-- EN: *Discussion Project Updates* -->
<!-- === -->
<!-- AI: *ディスカッションプロジェクトの最新情報* -->
<!-- === -->
**議論・プロジェクトの最新状況**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * Project Molière launching in two weeks -->
<!-- === -->
<!-- AI: * プロジェクト・モリエールは2週間後に開始される -->
<!-- === -->
-   Project Molièreを2週間後にローンチする。
<!-- >>> -->


<!-- <<< -->
<!-- EN: *New Action Items* -->
<!-- === -->
<!-- AI: *新たなアクション項目* -->
<!-- === -->
**新しいアクションアイテム**
<!-- >>> -->


<!-- <<< -->
<!-- EN: * TODO (martym): Raise AnnotationConsistencyTooEventual threshold -->
<!-- EN: * TODO (jennifer): Analyze the increased ticket workload -->
<!-- EN: * TODO (docbrown): Return instance count to normal and return resources -->
<!-- === -->
<!-- AI: * TODO (martym)：AnnotationConsistencyTooEventualの閾値を引き上げる -->
<!-- AI: * TODO (jennifer)：チケットのワークロード増加を分析する -->
<!-- AI: * TODO (docbrown)：のインスタンス数を通常に戻し、リソースを解放する -->
<!-- === -->
-   TODO (martym)：AnnotationConsistencyTooEventualのしきい値を引き上げる。

-   TODO (jennifer)：増えたチケットの作業量を分析する。

-   TODO (docbrown)：インスタンス数を通常に戻し、リソースを返す。
<!-- >>> -->
