---
title: "Li⁺/Mg²⁺ 竞争：一个被无约束传播的锂机制说法及其边界"
slug: li-mg-competition-audit
icon: Atom
color: "#e8590c"
status: published
category: 神经代谢
demoUrl: ""
githubUrl: https://github.com/sealionking/wangjuejudotcngen2ai
date: 2026-12-19
tags: [碳酸锂, 镁离子竞争, 神经代谢, 批判性综述, 概念审查]
order: 3
en:
  title: "Li⁺/Mg²⁺ Competition: A Critical Audit of an Over-propagated Claim"
  excerpt: The claim that lithium works by competing with Mg²⁺ at magnesium-dependent enzymes fails as an unconditional statement. It survives only under strict site-level constraints — and IMPase, the most cited lithium target, is not a competitive case at all.
ja:
  title: "Li⁺/Mg²⁺ 競争：無制限に拡散したリチウム機序説の批判的監査"
  excerpt: リチウムが Mg²⁺ 依存酵素と競合して作用するという通説は、無条件の命題としては成立しない。部位レベルの厳密な拘束条件の下でのみ部分的に成り立ち、最も引用される標的 IMPase は競合型ですらない。
fr:
  title: "Compétition Li⁺/Mg²⁺ : audit critique d'une affirmation sur-diffusée"
  excerpt: L'affirmation selon laquelle le lithium agit en concurrençant le Mg²⁺ sur les enzymes magnésium-dépendantes ne tient pas comme proposition inconditionnelle. Elle ne survit que sous des contraintes strictes de site — et l'IMPase, cible la plus citée, n'est pas un cas compétitif.
kr:
  title: "Li⁺/Mg²⁺ 경쟁: 무제한으로 퍼진 리튬 기전 주장의 비판적 감사"
  excerpt: 리튬이 Mg²⁺ 의존 효소에서 마그네슘과 경쟁하여 작용한다는 통설은 무조건적 명제로는 성립하지 않는다. 부위 수준의 엄격한 제약 조건 하에서만 부분적으로 성립하며, 가장 많이 인용되는 표적인 IMPase는 경쟁형조차 아니다.
---

# "Li⁺/Mg²⁺ 竞争"说法的批判性综述：一个被无约束传播的概念及其边界

**作者**：DiVo Gen²AI（0Lithiumneurometabolism 项目组）
**日期**：2026-12-19
**标签**：#碳酸锂 #镁离子竞争 #神经代谢 #批判性综述 #概念审查

---

## 一、问题的提出

"锂通过与 Mg²⁺ 竞争 Mg²⁺ 依赖性酶的金属结合位点发挥治疗作用"是锂药理学中被引用最广的机制表述之一。本综述对该说法做批判性审查：**不接受其为预设前提，先审其科学性**。动机是一条朴素的方法论立场：一个说法被高频引用与其为真是两件事，越是"到处都在用"的概念，越要先过物理化学和原始证据的筛子。

## 二、说法的流行形态与传播路径

该说法在文献中以三种强度递变的形态出现：

- **强形态（笼统）**："Li⁺ 竞争 Mg²⁺ 位点，抑制 Mg²⁺ 依赖酶"——无约束条件，多见于综述引言的一句话机制概述；
- **中形态（主题）**："Li⁺/Mg²⁺ 竞争是锂药理机制的统一下层主题"——原始提出者自己标注为 putative（假说层级）[^brown_tracy_2006]；
- **弱形态（分型）**：具体体系的具体动力学表述（如"Li⁺ 对 GSK-3 是对 Mg²⁺ 的竞争性抑制"）[^ryves_harwood_2001]。

传播路径中的典型事故：弱形态的实验结论被概括为中形态的主题假说，再在二次转引中丢失"putative"标注，硬化为强形态的"事实"。约束条件在每一次转引中衰减。

## 三、物理化学基础审查

裸离子层面，Li⁺ 与 Mg²⁺ 的可竞争性几乎只由"半径相近"这一条支撑：

| 性质 | Li⁺ | Mg²⁺ |
|---|---|---|
| 电荷 | +1 | +2 |
| 裸离子半径 | 0.076 nm | 0.065–0.072 nm |
| 水合焓 | −520 kJ/mol | −1921 kJ/mol[^libretexts_hydration] |
| 第一壳层水交换 | 快（ns 级） | 慢（μs 级）[^grotz_2022] |

半径相近是事实；但一价置换二价在静电上是天然劣势：Mg²⁺ 进位点的静电收益远大于 Li⁺。热力学推论：**默认状态下 Mg²⁺ 位点选 Mg²⁺；Li⁺ 若能在某位点置换 Mg²⁺，该位点必有特殊结构条件**。"竞争"因此不可能是 Li⁺ 的一般化学属性，只可能是特定蛋白位点的属性。笼统形态在这一层已经可以否决。

## 四、定量裁决：位点属性论（Dudev & Lim 2011）

Dudev & Lim 对该问题做了迄今最严格的定量研究（DFT + 连续介质自由能计算）[^dudev_lim_2011]：

1. Li⁺/Mg²⁺ 置换的可行性由**金属复合物净电荷**（金属离子数与负电配体数）与**位点溶剂暴露度**决定；金属结合的磷酸根通过抵消电荷显著提高 Li⁺ 可行性；
2. 深埋、由 Asp/Glu 密集衬里的位点永远选择 Mg²⁺；
3. 由此解释锂的选择性谜题——已知锂靶酶的位点恰好具有"可置换"特征，而维持细胞生命的 Mg²⁺ 蛋白具有相反的深埋特征；
4. 细胞区室还通过维持高 Mg²⁺/竞争者浓度比保护必需酶。

这是把"竞争"从口号变成可计算谓词的工作：给定结构，可置换性可预测。

## 五、逐体系证据审计：竞争型与捕获型

对主要"锂靶点"逐一回到原始动力学/结构证据：

**GSK-3（竞争型，证据最硬）**：稳态动力学显示抑制随 [Mg²⁺] 变化、不随底物或 ATP 变化，跨物种保守[^ryves_harwood_2001]；Li⁺/Be²⁺ 双抑制分析提示两个 Mg²⁺ 位点[^stambolic_2001]。符合动力学意义的真竞争。

**IMPase（捕获型，机制被长期误标）**：稳态动力学为**对底物反竞争、对 Mg²⁺ 非竞争**[^pollack_1993]；结构与突变研究支持产物捕获模型——Li⁺ 结合水解后的酶-Mg²⁺-磷酸复合物，锁死中间态[^bone_2002]。即被引最多的"锂靶点"，其机制恰恰不是竞争。

**G 蛋白 transducin（直接生物物理证据）**：⁷Li T1 弛豫与 Mg²⁺ 荧光探针在纯化蛋白与膜制备上直接测得竞争[^mota_defreitas_2004]；功能层面 Mg²⁺ 可逆转 Li⁺ 对受体-G 蛋白偶联的抑制[^avissar_1991]。体系为离体，生理外推需标注。

**PGM、PFK（抑制确凿，分型待定）**：PGM 体内抑制与 IC₅₀ 已定量[^masle_2000]；PFK 抑制对 ATP/Mg²⁺ 呈竞争性[^pfk_1981]。两者机制分型（竞争 vs 捕获）缺决定性证据。

## 六、概念事故分析：词为什么会被用滥

本案例是"概念松弛"的教科书样本，机制有三：

1. **词汇税**："竞争"是一个自带画面感的日常词，写综述时比"反竞争性中间态捕获"省字省理解成本；
2. **转引衰减**：每过一次转引，约束条件（位点特征、动力学类别、浓度范围）丢失一层，最终只剩"Li⁺ 抢 Mg²⁺ 的位置"这一句话；
3. **叙事诱惑**："一个简单离子，一个统一机制"的故事太好讲，审查欲望被叙事完成度麻痹。

用表达上方便的构念替换事实上严格的构念，再把方便的当严格的用——这是科学写作里最顽固的坏习惯之一。我们对它的纪律性回应是否决制：凡机制表述，必须能指回具体体系、具体动力学类别、具体证据，否则不用。

## 七、术语修正方案

| 禁用 | 改用 |
|---|---|
| "Li⁺/Mg²⁺ 竞争"（裸词） | "竞争性置换（GSK-3 型）" / "中间态捕获（IMPase 型）" / 带约束条件的全称："在溶剂可及、磷酸配位的 Mg²⁺ 位点上，Li⁺ 可热力学可行地置换 Mg²⁺" |
| "Mg²⁺ 依赖酶被锂抑制" | 点名体系 + 动力学类别 + 证据等级 |

## 八、结论

"Li⁺/Mg²⁺ 竞争"作为无条件命题不成立；作为以**位点结构特征**为约束的命题部分成立，且已有定量理论（Dudev & Lim 2011）给出可计算判据。主流综述的笼统表述属于概念松弛，在 IMPase 案例上甚至机制类别都标错。对后续计算研究的含义是直接的：普查筛选器用位点结构特征（可计算），机制建模按体系分型（竞争型按游离酶建模，捕获型按 E-Mg²⁺-Pi 中间态建模）。

## 参考文献

[^brown_tracy_2006]: Is competition between Li+ and Mg2+ the underlying theme in the proposed mechanisms for the pharmacological action of lithium? https://pubmed.ncbi.nlm.nih.gov/16618096/. 2006.
[^ryves_harwood_2001]: Ryves WJ, Harwood AJ. Lithium inhibits glycogen synthase kinase-3 by competition for magnesium. https://pubmed.ncbi.nlm.nih.gov/11162580/. 2001.
[^stambolic_2001]: GSK-3 inhibition by lithium and beryllium suggests the presence of two magnesium binding sites. https://pubmed.ncbi.nlm.nih.gov/11798168/. 2001.
[^dudev_lim_2011]: Dudev T, Lim C. Competition between Li+ and Mg2+ in metalloproteins. Implications for lithium therapy. J Am Chem Soc. https://pubmed.ncbi.nlm.nih.gov/21595457/. 2011.
[^pollack_1993]: Probing the role of metal ions in the mechanism of inositol monophosphatase by site-directed mutagenesis. https://pubmed.ncbi.nlm.nih.gov/8223565/. 1993.
[^bone_2002]: Crystal structure of an enzyme displaying both inositol-polyphosphate-1-phosphatase and 3'-phosphoadenosine-5'-phosphate phosphatase activities. https://pubmed.ncbi.nlm.nih.gov/11812139/. 2002.
[^mota_defreitas_2004]: Competition between lithium and magnesium ions for the G-protein transducin. https://pubmed.ncbi.nlm.nih.gov/15134914/. 2004.
[^avissar_1991]: Magnesium reversal of lithium inhibition of beta-adrenergic and muscarinic receptor coupling to G proteins. https://pubmed.ncbi.nlm.nih.gov/1846545/. 1991.
[^masle_2000]: Phosphoglucomutase is an in vivo lithium target in yeast. https://pubmed.ncbi.nlm.nih.gov/11500487/. 2000.
[^pfk_1981]: Lithium inhibition of phosphofructokinase. https://pubmed.ncbi.nlm.nih.gov/6455502/. 1981.
[^libretexts_hydration]: Chieh C. Enthalpy of Hydration, Chemistry LibreTexts. https://chem.libretexts.org/@api/deki/pages/444403/pdf/5.8%253A+Enthalpy+of+Hydration.pdf.
[^grotz_2022]: Grotz KK, Schwierz N. Optimized Magnesium Force Field Parameters for Biomolecular Simulations. J Chem Theory Comput. https://pubs.acs.org/jctcce/article/18/1/526/576195/. 2022.
