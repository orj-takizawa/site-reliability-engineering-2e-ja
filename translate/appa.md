<a id="appa"></a>
<!-- <<< -->
<!-- EN: == Calculating the ROI of Training Investment -->
<!-- === -->
<!-- AI: == トレーニング投資のROIの算出 -->
<!-- === -->
# 付録A トレーニング投資のROIの算出
<!-- >>> -->


<!-- <<< -->
<!-- EN: Let’s consider a hypothetical scenario of a company that is planning to hire 20 SREs in a calendar year and wants to assess the potential ROI of spinning up a training program. We need to estimate the cost to hire and onboard a new SRE for the "sink or swim" (no training) and "with training" scenarios (<<appa_table_01>>). -->
<!-- === -->
<!-- AI: の仮定的なシナリオを例に考えてみよう。ある企業が、 1暦年内に20名のSREを採用する計画であり、トレーニングプログラムを立ち上げることで得られる潜在的なROIを評価したいと考えている。ここでは、「放任型」（トレーニングなし）と「トレーニングあり」のシナリオについて、新規SREの採用およびオンボーディングにかかるコストを見積もる必要がある（<<appa_table_01,表A-1>>）。 -->
<!-- === -->
ある企業が、1暦年のあいだに20人のSREを採用することを計画していて、トレーニングプログラムを立ち上げた場合に見込めるROIを評価したいという、仮のシナリオを考えてみましょう。「沈むか泳ぐか」（トレーニングなし）と「トレーニングあり」のそれぞれのシナリオについて、新しいSREを採用し、オンボーディングするコストを見積もる必要があります（[表A-1](#appa_table_01)）。
<!-- >>> -->


<!-- <<< -->
<!-- EN: .Hypothetical ROI calculation for training investment -->
<!-- EN: [options="header"] -->
<!-- EN: |=== -->
<!-- EN: |Factor |"Sink or swim" |"With training" -->
<!-- EN: -->
<!-- EN: |Time to find and onboard a new hire -->
<!-- EN: |12 weeks -->
<!-- EN: |Same -->
<!-- EN: -->
<!-- EN: |Effort to find and onboard a new hire -->
<!-- EN: |1 week recruiter/interviewer time, $10,000 in advertising, travel, relocation, etc. -->
<!-- EN: |Same -->
<!-- EN: -->
<!-- EN: |Time from onboarding to fully actualized and productive SRE -->
<!-- EN: |12 weeks -->
<!-- EN: |8 weeks, 4 weeks = rate at which training accelerates ramp-up -->
<!-- EN: -->
<!-- EN: |Time to complete onboarding training -->
<!-- EN: |0 -->
<!-- EN: |1 week -->
<!-- EN: -->
<!-- EN: |Effort to train -->
<!-- EN: |0 -->
<!-- EN: |1 week mentor/instructor time per new hire -->
<!-- EN: -->
<!-- EN: |Rate of attrition within the first year -->
<!-- EN: |10% -->
<!-- EN: |5% -->
<!-- EN: -->
<!-- EN: |=== -->
<!-- === -->
<!-- AI: .トレーニング投資に対する仮定的な ROI計算 -->
<!-- AI: [options="header"] -->
<!-- AI: |=== -->
<!-- AI: |要因 |「自力で切り抜ける」 |「トレーニングあり」 -->
<!-- AI: -->
<!-- AI: |新規採用者の発見から入社までの期間 -->
<!-- AI: |12週間 -->
<!-- AI: |同じ -->
<!-- AI: -->
<!-- AI: |新規採用者の発見と入社手続きにかかる労力 -->
<!-- AI: |採用担当者／面接官の時間1週間、広告費、出張費、転居費用など10,000ドル -->
<!-- AI: |同じ -->
<!-- AI: -->
<!-- AI: |入社からSREとして完全に能力を発揮し、生産性が高い状態になるまでの期間 -->
<!-- AI: |12週間 -->
<!-- AI: |8週間、 4週間＝トレーニングによって実務への適応が加速する割合 -->
<!-- AI: -->
<!-- AI: |オンボーディングトレーニングの完了までの期間 -->
<!-- AI: |0 -->
<!-- AI: |1週間 -->
<!-- AI: -->
<!-- AI: |トレーニングにかかる労力 -->
<!-- AI: |0 -->
<!-- AI: |新入社員1人あたり、メンター／指導者の時間が1週間 -->
<!-- AI: -->
<!-- AI: |入社後1年以内の離職率 -->
<!-- AI: |10％ -->
<!-- AI: |5％ -->
<!-- AI: -->
<!-- AI: |=== -->
<!-- === -->
<a id="appa_table_01"></a>
**表A-1. トレーニング投資に対する仮のROI計算**

| 要因 | 「沈むか泳ぐか」 | 「トレーニングあり」 |
| --- | --- | --- |
| 新しく採用する人を見つけ、オンボーディングするまでの時間 | 12週間 | 同じ |
| 新しく採用する人を見つけ、オンボーディングする労力 | 採用担当者／面接官の時間1週間、広告、出張、転居などに10,000ドル | 同じ |
| オンボーディングから、十分に力を発揮して生産的に働けるSREになるまでの時間 | 12週間 | 8週間（トレーニングによって立ち上がりが4週間早まる） |
| オンボーディングのトレーニングを終えるまでの時間 | 0 | 1週間 |
| トレーニングの労力 | 0 | 新しく採用した人1人あたり、メンター／講師の時間1週間 |
| 1年目の離職率 | 10% | 5% |
<!-- >>> -->
<!-- 作業者メモ :: 原文の「4 weeks = rate at which training accelerates ramp-up」は、rate と書かれているが、実際には早まる週数を指しているように見える。 -->


<!-- <<< -->
<!-- EN: The annual cost to hire and ramp-up the new SREs in this hypothetical scenario is: -->
<!-- === -->
<!-- AI: この仮定的なシナリオにおける、新規SREの採用および業務に慣れさせるための年間コストは以下の通りだ： -->
<!-- === -->
この仮のシナリオで、新しいSREの採用と立ち上がりにかかる年間のコストは、次のとおりです。
<!-- >>> -->


<!-- <<< -->
<!-- EN: * _"Sink or swim": (12 + 1 + 12 weeks) × (20 + (10% × 20)) = 550 weeks + $220,000_ -->
<!-- === -->
<!-- AI: * _「研修なし」の場合：(12 + 1 + 12 週間) × (20 + (10% × 20)) = 550 週間 + 220,000 ドル_ -->
<!-- === -->
-   「沈むか泳ぐか」：(12 + 1 + 12週間) × (20 + (10% × 20)) = 550週間 + 220,000ドル
<!-- >>> -->


<!-- <<< -->
<!-- EN: * _"With training": (12 + 1 + 8 + 1 + 1 weeks) × (20 + (5% × 20)) = 483 weeks + $210,000_ -->
<!-- === -->
<!-- AI: * _「トレーニングあり」の場合：(12 + 1 + 8 + 1 + 1 週間) × (20 + (5% × 20)) = 483 週間 + 210,000 ドル_ -->
<!-- === -->
-   「トレーニングあり」：(12 + 1 + 8 + 1 + 1週間) × (20 + (5% × 20)) = 483週間 + 210,000ドル
<!-- >>> -->


<!-- <<< -->
<!-- EN: The ROI of the training program is thus expected to be 67 weeks + $10,000. -->
<!-- === -->
<!-- AI: したがって、トレーニングプログラムのROIは67週間＋10,000ドルになると期待される。 -->
<!-- === -->
したがって、トレーニングプログラムのROIは、67週間 + 10,000ドルになると見込まれます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: You can start by estimating training program impact in this way, and then refine those estimates with program and organizational data once the onboarding program is spun up. -->
<!-- === -->
<!-- AI: まずはこのようにしてトレーニングプログラムの影響を推定し、その後、トレーニングプログラムが立ち上がった段階で、プログラムや組織のデータを用いてその推定値を精緻化すればよい。 -->
<!-- === -->
まずはこのようにしてトレーニングプログラムの影響を見積もることから始め、オンボーディングのプログラムが立ち上がったら、プログラムと組織のデータを用いて、その見積もりを精緻にしていくことができます。
<!-- >>> -->


<!-- <<< -->
<!-- EN: [TIP] -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: [TIP] -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここから] リス -->
:::{TIP}
<!-- >>> -->


<!-- <<< -->
<!-- EN: Set up a spreadsheet with the cost estimates that automatically calculates ROI for the training program. This allows you to quickly revise your assumptions based on stakeholder feedback or new information. State your assumptions clearly so stakeholders can see how you arrived at the calculated ROI and evaluate its credibility for themselves. -->
<!-- === -->
<!-- AI: コスト見積もりを記載したスプレッドシートを作成し、トレーニングプログラムのROIが自動的に計算されるようにする。これにより、ステークホルダーからのフィードバックや新しい情報に基づいて、仮定を迅速に見直すことができる。ステークホルダーが計算されたROIの導出過程を把握し、その信頼性を自ら評価できるよう、仮定を明確に記述する。 -->
<!-- === -->
コストの見積もりを入れ、トレーニングプログラムのROIを自動的に計算するスプレッドシートを用意します。そうすれば、ステークホルダーからのフィードバックや新しい情報に基づいて、仮定を迅速に見直せます。算出したROIにどのようにたどり着いたのかをステークホルダーが把握し、その信憑性をステークホルダー自身で評価できるように、仮定を明確に記述します。
<!-- >>> -->


<!-- <<< -->
<!-- EN: ==== -->
<!-- === -->
<!-- AI: ==== -->
<!-- === -->
<!-- [動物ここまで] リス -->
:::
<!-- >>> -->
