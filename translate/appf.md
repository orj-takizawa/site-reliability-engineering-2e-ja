<a id="appf"></a>
<!-- <<< -->
<!-- EN: == The Mathematics of Latency Alerting -->
<!-- === -->
<!-- AI: == 遅延アラートの数学的基礎 -->
<!-- === -->
# 付録F レイテンシーのアラートの数学
<!-- >>> -->


<!-- <<< -->
<!-- EN: Formally, assume that there is a set of user-generated workloads latexmath:[w \in W] that are independently run on a service. Additionally, there is some metric latexmath:[m: W \to R] that measures the performance of the workload on the service, such as latency. -->
<!-- === -->
<!-- AI: 形式的に、がユーザー生成のワークロードのセットであると仮定する latexmath:[w∈W] が、あるサービス上で独立して実行されると仮定する。さらに、あるメトリック latexmath:[mが存在する：W→R] サービス上のワークロードのパフォーマンス（遅延など）を測定する。 -->
<!-- === -->
形式的には、あるサービス上で独立に実行される、ユーザーが生成したワークロードの集合 $w \in W$ があると仮定します。さらに、レイテンシーのように、サービス上でのワークロードのパフォーマンスを測定するメトリクス $m: W \to R$ があるとします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: You partition the workloads latexmath:[W] into latexmath:[N] distinct and disjoint cohorts latexmath:[C_i], where latexmath:[1 \le i \le N], such that latexmath:[\cup_{i \le N} C_i = W]. -->
<!-- === -->
<!-- AI: ワークロードをパーティション分割する latexmath:[W] を latexmath:[N] 個の互いに交わらないコホート latexmath:[Ci]、ここで latexmath:[1≤i≤N]、かつ latexmath:[∪i≤NCi=W]. -->
<!-- === -->
ワークロード $W$ を、$N$ 個の相異なる、互いに素なコホート $C_i$（ここで $1 \le i \le N$）に分割し、$\cup_{i \le N} C_i = W$ となるようにします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Because each workload is (essentially) unique—they may write to different files, compute on different data, be executed on different clusters, etc.—you must cluster workloads in a fuzzy way that captures human expectations of equivalence. Cohorts need to be fine-grained enough to separate workloads with distinct behavior and coarse enough to maintain a reasonable signal-to-noise ratio. A cohort latexmath:[C_i] is considered "meaningful" if it meets a minimum cardinality threshold latexmath:[B] (e.g., latexmath:[B \ge 10,000]), and its variance is small relative to its mean: -->
<!-- === -->
<!-- AI: 各ワークロードは（本質的に）一意であるため――異なるファイルへの書き込み、異なるデータに対する計算、異なるクラスタ上での実行などが考えられる――人間が期待する等価性を捉えるような、あいまいな方法でワークロードをクラスタリングする必要がある。コホートは、異なる振る舞いを示すワークロードを分離できるほどきめ細かく、かつ、妥当な信号対雑音比を維持できるほど粒度の粗いものである必要がある。あるコホート latexmath:[Ci] は、最小カーディナリティの閾値 latexmath:[B] （例： latexmath:[B≥10,000])であり、その分散は平均に比べて小さい： -->
<!-- === -->
各ワークロードは（本質的に）一意です。異なるファイルに書き込むことも、異なるデータに対して計算することも、異なるクラスターで実行されることもあります。そのため、人間が期待する等価性を捉えるような、あいまいな方法でワークロードをクラスタリングする必要があります。コホートは、異なる振る舞いを示すワークロードを分けられるほどきめ細かく、かつ妥当なSN比を維持できるほど粗い必要があります。コホート $C_i$ は、カーディナリティの最小のしきい値 $B$（たとえば $B \ge 10,000$）を満たし、かつ、その分散が平均に比べて小さい場合に、「意味がある」とみなされます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: CV(C_i) = \frac{ \sqrt{ Var(m(C_i)) } }{ \bar m(C_i) } \le K -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: CC(Ci)=Var(m(Ci))m¯(Ci)≤K -->
<!-- AI: ++++ -->
<!-- === -->
$$
CV(C_i) = \frac{ \sqrt{ Var(m(C_i)) } }{ \bar m(C_i) } \le K
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: where: -->
<!-- === -->
<!-- AI: ここで： -->
<!-- === -->
ただし、次のとおりとします。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: K \le 0.5 -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: K≤0.5 -->
<!-- AI: ++++ -->
<!-- === -->
$$
K \le 0.5
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: The goal is to maximize the number of workloads that fall into these meaningful cohorts; typically, we aim for the union of meaningful cohorts to cover at least 65% of the total workloads, latexmath:[W]. -->
<!-- === -->
<!-- AI: 目標は、これらの意味のあるコホートに分類されるワークロードの数を最大化することである。通常、意味のあるコホートの和集合が合計ワークロードの少なくとも65％をカバーすることを目指す。 latexmath:[W]。 -->
<!-- === -->
目標は、こうした意味のあるコホートに入るワークロードの数を最大化することです。通常は、意味のあるコホートの和集合が、ワークロード全体 $W$ の少なくとも65%をカバーすることを目指します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Once cohorts have been defined, compute baseline performance expectations. For simplicity, you can assume that for a given cohort latexmath:[C_i], the performance of its workloads is independent and identically distributed, following an underlying normal distribution: -->
<!-- === -->
<!-- AI: コホートが定義されたら、ベースラインのパフォーマンス期待値を算出する。シンプルさの観点から、特定のコホート latexmath:[Ci]について、そのワークロードのパフォーマンスは独立かつ同一分布に従い、基礎となる正規分布に従うと仮定できる： -->
<!-- === -->
コホートを定義したら、ベースラインとなるパフォーマンスの期待値を算出します。簡単のため、あるコホート $C_i$ について、そのワークロードのパフォーマンスは独立同分布であり、基礎となる正規分布に従うと仮定できます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: m(w) \sim N(\mu_i, \sigma_i^2) \text{ for } w \in C_i -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: m(w)～N(μi,σi2) for w∈Ci -->
<!-- AI: ++++ -->
<!-- === -->
$$
m(w) \sim N(\mu_i, \sigma_i^2) \text{ for } w \in C_i
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: In practice, we use a 30- to 60-day baseline dataset to estimate the mean latexmath:[\mu_i] and standard deviation latexmath:[\sigma_i] of the measure for each cohort. -->
<!-- === -->
<!-- AI: 実際には、30～60日間のベースラインデータセットを用いて、平均の推定量を算出する latexmath:[μi] と標準偏差 latexmath:[σiの平均値と標準偏差を推定している。] コホートごとに測定値を算出する。 -->
<!-- === -->
実際には、30〜60日分のベースラインのデータセットを用いて、コホートごとに、測定値の平均 $\mu_i$ と標準偏差 $\sigma_i$ を推定しています。
<!-- >>> -->


<!-- <<< -->
<!-- EN: This statistical model enables you to compute the likelihood of any particular observation using the standard score, or _z_-score, which measures the number of standard deviations an observation is from the mean: -->
<!-- === -->
<!-- AI: この統計モデルを用いれば、標準スコア（_zスコア_）を用いて、特定の観測値が平均から何標準偏差離れているかを表す指標に基づき、その観測値の尤度を計算することができる： -->
<!-- === -->
この統計モデルによって、標準スコア、つまりzスコアを用いて、任意の観測値の尤度を計算できます。zスコアは、観測値が平均から標準偏差いくつ分離れているかを表します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: z_w = \frac{m(w) \- \mu_i}{\sigma_i}, \text{ for } w \in C_i -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: zw=m(w)\−μiσi, について w∈Ci -->
<!-- AI: ++++ -->
<!-- === -->
$$
z_w = \frac{m(w) - \mu_i}{\sigma_i}, \text{ for } w \in C_i
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: For stationary, well-behaved measures, _z_-scores will follow a standard normal (latexmath:[N(0, 1)]) distribution. For a given _z_-score threshold, latexmath:[z_{thr}] (e.g., latexmath:[z_{thr} = 2]), we define our detection metric as the observed proportion of workloads in a test set, latexmath:[W_{test}], with _z_-scores greater than latexmath:[z_{thr}]: -->
<!-- === -->
<!-- AI: 定常的で性質が安定した測定値の場合、__zスコアは__標準正規分布（latexmath:[Nの分布に従う。(0,1)]) 分布。所定__のzスコアの__閾値に対して、 latexmath:[zthr] （例： latexmath:[zthr=2]) であるため、検出メトリックをテストセット内のワークロードの観測された割合、 latexmath:[Wtestes]、__zスコア__が latexmath:[zthr]: -->
<!-- === -->
定常的で性質のよい測定値では、zスコアは標準正規分布（$N(0, 1)$）に従います。zスコアのしきい値 $z_{thr}$（たとえば $z_{thr} = 2$）が与えられたとき、検出のメトリクスを、テストセット $W_{test}$ の中で、zスコアが $z_{thr}$ を超えるワークロードの、観測された割合として定義します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: D(W_{test}, z_{thr}) = \frac{|{w \in W_{test} : z_w \> z_{thr}}|}{|W_{test}|} -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: D(Wtest,zthr)=|w∈Wtest:zwzthr||Wtest| -->
<!-- AI: ++++ -->
<!-- === -->
$$
D(W_{test}, z_{thr}) = \frac{|{w \in W_{test} : z_w > z_{thr}}|}{|W_{test}|}
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: For a perfect normal distribution, you would expect 2.28% of _z_-scores to exceed a value of 2. Empirically, we often find this baseline to be slightly higher, around 4%, due to imperfections in the model and natural evolution of the system. A significant increase in this proportion is a strong indicator of a service-wide regression. -->
<!-- === -->
<!-- AI: 完全な正規分布の場合、_zスコアの2_._28%が_ 2を超えることが期待される。実測上、モデルの不完全さやシステムの自然な進化により、この基準値は 4%前後とわずかに高くなることが多い。この割合が著しく増加することは、サービス全体にわたる性能低下の強力な指標となる。 -->
<!-- === -->
完全な正規分布であれば、zスコアの2.28%が2を超えると予想されます。経験的には、モデルの不完全さとシステムの自然な進化のために、このベースラインは少し高く、4%前後になることがよくあります。この割合が大幅に増加したら、それはサービス全体のリグレッションの強力な指標です。
<!-- >>> -->


<!-- <<< -->
<!-- EN: This basic statistical technique can be extended. For metrics that are not normally distributed (e.g., latencies are often log-normally distributed), an empirical distribution can be used instead of a parametric one. Furthermore, a hierarchical Bayesian approach can be used to aggregate workloads from smaller, "unmeaningful" cohorts, allowing them to be included in the regression detection model. -->
<!-- === -->
<!-- AI: この基本的な統計テクニックは拡張が可能だ。正規分布に従わないメトリクス（例えば、遅延は対数正規分布に従うことが多い）については、パラメトリックな分布の代わりに経験的分布を用いることができる。さらに、階層ベイズアプローチを用いて、小規模で「意味のない」コホートからのワークロードを集約し、それらを回帰検出モデルに組み込むことが可能になる。 -->
<!-- === -->
この基本的な統計の手法は拡張できます。正規分布に従わないメトリクス（たとえば、レイテンシーは対数正規分布に従うことが多い）には、パラメトリックな分布の代わりに経験的分布を用いることができます。さらに、階層ベイズのアプローチを用いれば、小さな「意味のない」コホートのワークロードを集計して、リグレッション検出のモデルに含めることもできます。
<!-- >>> -->
