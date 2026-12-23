<a id="appe"></a>
<!-- <<< -->
<!-- EN: == The Mathematics of Composing SLOs -->
<!-- === -->
<!-- AI: == SLOの構成における数学的アプローチ -->
<!-- === -->
# 付録E SLOの合成の数学
<!-- >>> -->


<!-- <<< -->
<!-- EN: When composing SLOs, you can use a statistical model to calculate the best possible availability of your service based on the availability of its dependencies. This model is determined by the architectural pattern used to call the dependencies. -->
<!-- === -->
<!-- AI: SLOを策定する際、では、統計モデルを用いて、依存関係の可用性に基づいて、サービスの可能な限り最高の可用性を算出することができる。このモデルは、依存関係を呼び出すために使用されるアーキテクチャパターンによって決定される。 -->
<!-- === -->
SLOを合成するときには、統計モデルを用いて、依存対象の可用性に基づいて、サービスが達成しうる最高の可用性を計算できます。このモデルは、依存対象を呼び出すために使用されるアーキテクチャのパターンによって決定されます。
<!-- >>> -->


<a id="appn_observability_and_monitoring_appendix_x_serial_dependencies"></a>
<!-- <<< -->
<!-- EN: === Serial Dependencies -->
<!-- === -->
<!-- AI: === 直列依存関係 -->
<!-- === -->
## 直列の依存関係
<!-- >>> -->


<!-- <<< -->
<!-- EN: In a serial dependency chain, a request succeeds only if _all_ calls in the sequence succeed. -->
<!-- === -->
<!-- AI: 直列依存関係チェーンでは、シーケンス内の__すべての__呼び出しが成功した場合にのみ、リクエストは成功する。 -->
<!-- === -->
直列の依存関係の連鎖では、一連の呼び出しが「すべて」成功した場合にのみ、リクエストは成功します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Assume you have a Service A that calls Service B and then Service C. Their availability SLOs can be stated as probabilities of failure: -->
<!-- === -->
<!-- AI: サービス A がサービス B を呼び出し、続いてサービス C を呼び出すと仮定する。これらの可用性 SLO は、失敗確率として表すことができる： -->
<!-- === -->
サービスAが、サービスBを呼び出し、続いてサービスCを呼び出すと仮定します。これらの可用性のSLOは、失敗の確率として表せます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: * Service B has 80% availability, so its failure probability is: -->
<!-- EN: + -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: p_{fail(B)} = 1 - 0.80 = 0.2 -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- EN: * Service C has 90% availability, so its failure probability is: -->
<!-- EN: + -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: p_{fail(C)} = 1 - 0.90 = 0.1 -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: * サービスBの可用性は80%であるため、その失敗確率は： -->
<!-- AI: + -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: pfail(B)=1−0.80=0.2 -->
<!-- AI: ++++ -->
<!-- AI: * サービスCの可用性は90%であるため、その失敗確率は： -->
<!-- AI: + -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: pfail(C)=1−0.90=0.1 -->
<!-- AI: ++++ -->
<!-- === -->
-   サービスBの可用性は80%なので、失敗の確率は次のようになる。

    $$
    p_{fail(B)} = 1 - 0.80 = 0.2
    $$

-   サービスCの可用性は90%なので、失敗の確率は次のようになる。

    $$
    p_{fail(C)} = 1 - 0.90 = 0.1
    $$
<!-- >>> -->


<!-- <<< -->
<!-- EN: Assuming their failures are statistically independent, the probability of a successful call to Service A is the product of the success probabilities of its dependencies: -->
<!-- === -->
<!-- AI: 各失敗が統計的に独立していると仮定すると、サービスAへの呼び出しが成功する確率は、その依存関係の成功確率の積となる： -->
<!-- === -->
それぞれの失敗が統計的に独立していると仮定すると、サービスAの呼び出しが成功する確率は、依存対象の成功の確率の積になります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: P(A_{success}) = P(B_{success}) \times P(C_{success}) -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: PPAsuccess)=P(Bsuccess)×P(Csuccess) -->
<!-- AI: ++++ -->
<!-- === -->
$$
P(A_{success}) = P(B_{success}) \times P(C_{success})
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: P(A_{success}) = (1 - p_{fail(B)}) \times (1 - p_{fail(C)}) -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: P(Asuccess)=(1−pfail(B))×(1−pfail(C)) -->
<!-- AI: ++++ -->
<!-- === -->
$$
P(A_{success}) = (1 - p_{fail(B)}) \times (1 - p_{fail(C)})
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: Plugging in our numbers: -->
<!-- === -->
<!-- AI: 数値を代入すると： -->
<!-- === -->
数値を代入すると、次のようになります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: P(A_{success}) = (1 - 0.2) \times (1 - 0.1) = 0.8 \times 0.9 = 0.72 -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: P(Asuccess)=(1−0.2)×(1−0.1)=0.8×0.9=0.72 -->
<!-- AI: ++++ -->
<!-- === -->
$$
P(A_{success}) = (1 - 0.2) \times (1 - 0.1) = 0.8 \times 0.9 = 0.72
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: This means the highest possible availability for Service A is 72%. -->
<!-- === -->
<!-- AI: つまり、サービスAの最高可用性は72%となる。 -->
<!-- === -->
つまり、サービスAが達成しうる最高の可用性は72%です。
<!-- >>> -->


<a id="parallel-dependencies-with-hedging"></a>
<!-- <<< -->
<!-- EN: === Parallel Dependencies (with Hedging) -->
<!-- === -->
<!-- AI: === 並列依存関係（ヘッジ付き） -->
<!-- === -->
## 並列の依存関係（ヘッジ付き）
<!-- >>> -->


<!-- <<< -->
<!-- EN: In a parallel hedging pattern, a request fails only if _all_ parallel calls fail. -->
<!-- === -->
<!-- AI: 並列ヘッジパターンでは、__すべての__並列呼び出しが失敗した場合にのみ、リクエストは失敗する。 -->
<!-- === -->
並列のヘッジのパターンでは、並列の呼び出しが「すべて」失敗した場合にのみ、リクエストは失敗します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: Use the same Services B and C. The probability that Service A fails, latexmath:[p_{fail(A)}], is the probability that both B and C fail. Assuming independent failures, you can calculate this by multiplying their individual failure probabilities: -->
<!-- === -->
<!-- AI: 同じサービスBとCを用いる。サービスAが失敗する確率は、 latexmath:[pfail(A)]は、BとCの両方が失敗する確率である。故障が独立していると仮定すれば、それぞれの失敗確率を掛け合わせることでこれを計算できる： -->
<!-- === -->
同じサービスBとCを用います。サービスAが失敗する確率（$p_{fail(A)}$）は、BとCの両方が失敗する確率です。失敗が独立していると仮定すると、それぞれの失敗の確率をかけ合わせることで、これを計算できます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: p_{fail(A)} = p_{fail(B)} \times p_{fail(C)} -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: pfail(A)=pfail(B)×pfail(C) -->
<!-- AI: ++++ -->
<!-- === -->
$$
p_{fail(A)} = p_{fail(B)} \times p_{fail(C)}
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: Plugging in our numbers: -->
<!-- === -->
<!-- AI: 数値を代入すると： -->
<!-- === -->
数値を代入すると、次のようになります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: p_{fail(A)} = 0.2 \times 0.1 = 0.02 -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: pfail(A)=0.2×0.1=0.02 -->
<!-- AI: ++++ -->
<!-- === -->
$$
p_{fail(A)} = 0.2 \times 0.1 = 0.02
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: This gives Service A a failure probability of only 2%. The resulting availability for Service A is: -->
<!-- === -->
<!-- AI: これにより、サービスAの失敗確率はわずか2%となる。その結果、サービスAの可用性は次のようになる： -->
<!-- === -->
これにより、サービスAの失敗の確率はわずか2%になります。その結果、サービスAの可用性は次のようになります。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [latexmath] -->
<!-- EN: ++++ -->
<!-- EN: \begin{equation} -->
<!-- EN: P(A_{success}) = 1 - p_{fail(A)} = 1 - 0.02 = 0.98 -->
<!-- EN: \end{equation} -->
<!-- EN: ++++ -->
<!-- === -->
<!-- AI: [latexmath] -->
<!-- AI: ++++ -->
<!-- AI: P(Asuccess)=1−pfail(A)=1−0.02=0.98 -->
<!-- AI: ++++ -->
<!-- === -->
$$
P(A_{success}) = 1 - p_{fail(A)} = 1 - 0.02 = 0.98
$$
<!-- >>> -->


<!-- <<< -->
<!-- EN: With this architecture, Service A can achieve 98% availability. -->
<!-- === -->
<!-- AI: このアーキテクチャでは、サービスAは98%の可用性を実現できる。 -->
<!-- === -->
このアーキテクチャでは、サービスAは98%の可用性を達成できます。
<!-- >>> -->
