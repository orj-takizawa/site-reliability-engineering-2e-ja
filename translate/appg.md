<a id="appg"></a>
<!-- <<< -->
<!-- EN: == Modern Observability: Statistics and ML -->
<!-- === -->
<!-- AI: == 現代の可観測性：統計と機械学習 -->
<!-- === -->
# 付録G 現代のオブザーバビリティ：統計と機械学習
<!-- >>> -->


<!-- <<< -->
<!-- EN: This appendix provides a deeper look into the statistical and machine learning models we use for the intelligent alerting systems described in <<ch09>>. While the chapter focuses on the strategic shift away from static thresholds, here we explore the technical underpinnings of how we create alerts that are both precise and adaptive. -->
<!-- === -->
<!-- AI: この付録では、<<ch09,第9章で>>説明したインテリジェントなアラートシステムに使用している統計モデルおよび機械学習モデルについて、より深く掘り下げて解説する。同章では静的な閾値からの戦略的転換に焦点を当てているが、ここでは、精度が高くかつ適応性のあるアラートを作成するための技術的基盤について探求する。 -->
<!-- === -->
この付録では、[第9章](ch09.html#ch09) で説明したインテリジェントなアラートのシステムに使用している統計モデルと機械学習モデルを、さらに掘り下げて見ていきます。同章は静的なしきい値から離れる戦略的な転換に焦点を当てていますが、ここでは、精度が高く、かつ適応的なアラートを作成する方法の技術的基盤を探ります。
<!-- >>> -->


<a id="appn_observability_and_monitoring_appendix_x2_a_statistical_approach_for_error_rates"></a>
<!-- <<< -->
<!-- EN: === A Statistical Approach for Error Rates -->
<!-- === -->
<!-- AI: === エラー率に対する統計的アプローチ -->
<!-- === -->
## エラー率への統計的アプローチ
<!-- >>> -->


<!-- <<< -->
<!-- EN: To move away from static alerting thresholds, we see an opportunity to apply a more rigorous statistical approach. Consider one of the most common signals: error rates. For any given request, the outcome is binary—it either succeeds or fails. This scenario isn’t just a random stream of events; it is a classic statistical pattern that we can model with a _binomial distribution_. -->
<!-- === -->
<!-- AI: な静的アラート閾値から脱却するために、より厳密な統計的アプローチを適用する機会がある。最も一般的なシグナルの一つであるエラー率を考えてみよう。任意のリクエストについて、結果は二値的である――成功するか失敗するかだ。このシナリオは単なるランダムなイベントのストリームではなく、__二項分布__を用いてモデル化できる典型的な統計的パターンである。 -->
<!-- === -->
静的なアラートのしきい値から脱却するために、私たちは、より厳密な統計的アプローチを適用する機会があると考えています。最も一般的なシグナルの1つである、エラー率を考えてみましょう。どのリクエストでも、結果は二値です。成功するか、失敗するかのどちらかです。この状況は単なるランダムなイベントのストリームではなく、**二項分布**でモデル化できる典型的な統計的パターンです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: The first step is to teach our system what "normal" looks like for each individual service. Instead of a one-size-fits-all threshold, we establish a dynamic baseline error probability by analyzing the last two weeks of traffic. Without diving too much into mathematical formalisms, we use Wilson’s confidence interval to describe the expected distribution of errors, and if we go above the maximum expected error range, we alert (many statistical methods could be used here with similar results, but we have found this one to be robust and easy to implement).footnote:[The Wilson interval score is discussed in the sidebar <<ch08_using_binomial_testing>>.] -->
<!-- === -->
<!-- AI: 最初のステップは、個々のサービスごとに「正常」な状態がどのようなものかをシステムに学習させることだ。画一的な閾値の代わりに、過去2週間のトラフィックを分析して、動的なベースラインエラー確率を設定する。数学的な形式論にはあまり深く立ち入らず、エラーの期待分布を記述するためにウィルソンの信頼区間を用いる。そして、期待される最大エラー範囲を上回った場合にアラートを発する（ここには同様の結果が得られる統計的手法が他にも多くあるが、この手法は堅牢性が高く、実装も容易であることが判明している）。footnote:[ウィルソン区間スコアについては、サイドバー<<ch08_using_binomial_testing,「二項検定の利用>>」で解説している<<ch08_using_binomial_testing,。>>] -->
<!-- === -->
最初のステップは、個々のサービスごとに「正常」がどのようなものかをシステムに教えることです。画一的なしきい値の代わりに、直近2週間のトラフィックを分析して、動的なベースラインとなるエラーの確率を設定します。数学的な形式論にはあまり立ち入りませんが、エラーの期待される分布を表すのにWilsonの信頼区間を用い、期待されるエラーの範囲の最大値を上回ったらアラートを出します（ここでは、同じような結果が得られる多くの統計的手法を使用できますが、この手法は堅牢で実装しやすいことが分かっています）。[^1]
<!-- >>> -->


<!-- <<< -->
<!-- EN: This approach is naturally volume-aware. For a low-traffic service, the acceptable range of errors is wider, preventing alerts from a few random failures. For a high-volume service, the range becomes proportionally much tighter, making it sensitive to even minor upticks in the error rate that could impact thousands of users. This automatically solves the problem our old static thresholds never could, freeing SREs from tuning alerts and letting them trust that when an alarm does sound, it signifies a real deviation from the norm. -->
<!-- === -->
<!-- AI: このアプローチは、当然ながらトラフィック量を考慮している。トラフィックの少ないサービスでは、許容されるエラーの範囲が広くなり、偶発的な数件の失敗によるアラートを防ぐことができる。トラフィックの多いサービスの場合、許容範囲は比例して大幅に狭まり、数千人のユーザに影響を与えかねないエラー率のわずかな上昇にも感度が高まり、アラートが鳴った際にはそれが正常値からの真の偏差であることを確信できるようになる。これにより、従来の静的な閾値では決して解決できなかった問題が自動的に解決され、SREはアラートの微調整から解放され、アラートが鳴った際にはそれが正常値からの真の偏差であることを確信できるようになる。 -->
<!-- === -->
このアプローチは、もともとトラフィックの量を考慮しています。トラフィックの少ないサービスでは、許容されるエラーの範囲が広くなり、偶発的な少数の失敗によるアラートを防げます。トラフィックの多いサービスでは、範囲がそれに比例してずっと狭くなり、何千人ものユーザーに影響しうる、エラー率のわずかな上昇にも敏感になります。これにより、以前の静的なしきい値では決して解決できなかった問題が自動的に解決され、SREはアラートの微調整から解放されて、アラームが鳴ったときには、それが正常値からの真の偏差を意味していると信頼できるようになります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: It is relatively easy to implement and can be done in multiple ways, from expressing the binomial test directly in a monitoring system query language to building a periodic job that computes the upper bounds of the confidence interval and publishes them as a baseline metric for comparison. -->
<!-- === -->
<!-- AI: 実装は比較的容易であり、モニタリングシステムのクエリ言語で二項検定の式を直接記述する方法から、信頼区間の上限を計算し、比較用のベースラインメトリックとして公開する定期ジョブを構築する方法まで、複数の方法がある。 -->
<!-- === -->
実装は比較的容易で、方法は複数あります。モニタリングシステムのクエリー言語で二項検定を直接表現する方法から、信頼区間の上限を計算し、比較のためのベースラインのメトリクスとして公開する定期的なジョブを構築する方法まであります。
<!-- >>> -->


<a id="appn_observability_and_monitoring_appendix_x2_handling_cyclical_metrics_with_machine_learning"></a>
<!-- <<< -->
<!-- EN: === Handling Cyclical Metrics with Machine Learning -->
<!-- === -->
<!-- AI: === 機械学習を用いた周期的なメトリックの処理 -->
<!-- === -->
## 機械学習による周期的なメトリクスの扱い
<!-- >>> -->


<!-- <<< -->
<!-- EN: In many services, error rates are low and typically stable over the lifetime of the service. But other metrics, like resource usage (e.g., RAM, CPU), may not be. There may be daily or weekly patterns of peaks and troughs that correspond to how the service is used. How can we alert on unusual behavior for such services? Using simple statistical methods like the one described in the previous section won’t work. -->
<!-- === -->
<!-- AI: 多くのサービスにおいて、エラー率は低く、通常、サービスのライフサイクルを通じて安定している。しかし、リソース使用量（例： RAM、CPU）のような他のメトリクスはそうではない場合がある。サービスの利用状況に応じて、日次や週次でピークと谷が繰り返されるパターンが見られるかもしれない。このようなサービスにおいて、異常な振る舞いに対してどのようにアラートを発行すればよいのか。前節で説明したような単純な統計的手法では機能しない。 -->
<!-- === -->
多くのサービスでは、エラー率は低く、通常はサービスの存続期間を通じて安定しています。しかし、リソースの使用量（たとえばRAMやCPU）のようなほかのメトリクスは、そうではないかもしれません。サービスの使われ方に対応して、日ごとや週ごとのピークと谷のパターンがあるかもしれません。こうしたサービスで、異常な振る舞いに対してアラートを出すにはどうすればよいでしょうか。前の節で説明したような単純な統計的手法を使っても、機能しません。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Instead, we can train a machine learning model that predicts what we should expect now based on what was observed in the past. If what we see does not match what the model expects, we alert. Models can learn periodic behavior and provide confidence bounds. They can be trained for specific types of underlying data or be general time-series models, such as https://oreil.ly/QaS7X[TimesFM]. -->
<!-- === -->
<!-- AI: その代わりに、過去に観測されたデータに基づいて、現在どのような値が期待されるかを予測する機械学習モデルをトレーニングすることができる。観測された値がモデルの期待と一致しない場合、アラートを発する。モデルは周期的な振る舞いを学習し、信頼性区間を提供できる。特定の種類の基底データに合わせてトレーニングさせることも、link:https://oreil.ly/QaS7X[TimesFM]のような汎用的な時系列モデルとして利用することも可能だ。 -->
<!-- === -->
その代わりに、過去に観測されたものに基づいて、今どのような値になるはずかを予測する機械学習モデルを学習させることができます。実際に観測した値がモデルの予測と一致しなければ、アラートを出します。モデルは、周期的な振る舞いを学習し、信頼限界を示せます。モデルは、特定の種類の基礎データに向けて学習させることも、[TimesFM](https://oreil.ly/QaS7X) のような汎用的な時系列モデルにすることもできます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ML is incredibly powerful but comes with two important considerations: explainability and cost. Not every anomaly is problematic (for example, a one-off event can cause a sudden traffic spike even when the system as a whole is operating as intended), but when it is, it can be difficult to explain why. In addition, ML models are significantly more expensive than statistical models. Therefore, we can’t simply deploy them everywhere and forget about other monitoring approaches. -->
<!-- === -->
<!-- AI: 機械学習は極めて強力だが、説明可能性とコストという2つの重要な考慮事項が伴う。すべての異常が問題となるわけではない（例えば、システム全体が意図通りに動作している場合でも、単発の事象によってトラフィックが急増することがある）が、問題となる場合、その原因を説明するのは困難になり得る。さらに、機械学習モデルは統計モデルよりもはるかにコストがかかる。したがって、単に至る所にデプロイして、他の監視手法を無視することはできない。 -->
<!-- === -->
MLはきわめて強力ですが、説明可能性とコストという2つの重要な考慮事項が伴います。すべての異常が問題になるわけではありません（たとえば、システム全体としては意図どおりに動作していても、1回限りのイベントでトラフィックが急増することがあります）が、問題になる場合でも、その理由を説明するのが困難なことがあります。さらに、MLモデルは統計モデルよりもはるかにコストがかかります。したがって、MLモデルをあらゆるところにデプロイして、ほかのモニタリングの手法を忘れてしまうわけにはいきません。
<!-- >>> -->


<a id="a-cost-effective-application:-post-alert-analysis"></a>
<!-- <<< -->
<!-- EN: === A Cost-Effective Application: Post-Alert Analysis -->
<!-- === -->
<!-- AI: === 費用対効果の高いアプリケーション：アラート発生後の分析 -->
<!-- === -->
## 費用対効果の高い応用：アラート後の分析
<!-- >>> -->


<!-- <<< -->
<!-- EN: One area where we have found ML to be especially effective is post-alert analysis of anomalies. In <<ch10>>, we talked about investigation dashboards that are constructed dynamically in response to an alert. At this point, we have a strong prior signal (the alert fired), so now every anomaly is a potential clue. The cost of using an ML model is justified, and also much smaller, as we evaluate only when things are broken instead of at regular intervals. -->
<!-- === -->
<!-- AI: がMLを特に有効だと発見した分野の一つは、アラート発生後の異常分析だ。<<ch10,第10章>>では、アラートに応じて動的に構築される調査用ダッシュボードについて述べた。この段階では、強力な事前シグナル（アラートの発動）が存在するため、あらゆる異常が潜在的な手がかりとなる。MLモデルを使用するコストは正当化されるだけでなく、定期的な間隔ではなく、問題が発生した場合にのみ評価を行うため、コストもはるかに小さくなる。 -->
<!-- === -->
MLが特に効果的だと分かった分野の1つが、アラート後の異常の分析です。[第10章](ch10.html#ch10) では、アラートに応じて動的に構築される調査用のダッシュボードについて述べました。この時点では、強い事前のシグナル（アラートの発報）があるので、あらゆる異常が手がかりになりえます。評価するのは定期的にではなく、何かが壊れたときだけなので、MLモデルを使用するコストは正当化され、しかもずっと小さくなります。
<!-- >>> -->


[^1]: Wilsonの区間スコアについては、囲み記事 [「二項検定の利用」](ch08.html#ch08_using_binomial_testing) で説明しています。
