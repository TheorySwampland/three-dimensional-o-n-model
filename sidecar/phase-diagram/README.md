# 三维最近邻 $O(N)$ 铁磁相图文献表

[标准 BibTeX 书目](reference.bib) · 公开文献核对至 2026-12-19

本表供论文选引。点击引用键可读原文或查看出版记录。书目以刊本为主，表中凡写有版本号的定理和页码均按该版本定位。只核到摘要或由后文转述的地方另行标明。预印本逐条标注，物理推导和数值检验不充当严格定理。未定位到完整结果不能用作首证依据。

## 对照范围

考虑 $\mathbb Z^3$ 上的经典单位自旋 $S_x\in S^{N-1}$，零外场，权重为 $\exp(\beta\sum_{\{x,y\}} S_x\cdot S_y)$，每条无向最近邻边计一次。下列三项是待对照命题的范围，不代表已核验本组稿件。书目只含公开来源。

* **分类**　令 $\mathcal G_{\rm ti}$ 为平移不变 Gibbs 态集。平移遍历指在该集合中极端，纯态指在全部 DLR 态中极端。要核的是每个遍历态都纯，磁化向量 $\mu(S_0)$ 一一参数化这些态且长度相同，并由此得到任意平移不变 Gibbs 态的唯一方向分解。零磁化时参数集退化为单点 $\{0\}$，方向不再可辨。
* **有序区间**　记 $m^*(\beta)=\max_{\mu\in\mathcal G_{\rm ti}}\lVert\mu(S_0)\rVert$，$\mathcal O=\{\beta>0:m^*(\beta)>0\}$，$\beta_{\rm ord}=\inf\mathcal O$。分别核对全区间连续性、端点 $m^*(\beta_{\rm ord})=0$ 和 $\mathcal O=(\beta_{\rm ord},\infty)$。还要区分仅平移不变 Gibbs 态唯一与任意边界下全部 Gibbs 态唯一。
* **有序相涨落**　固定有限 $N$ 和 $\beta$。对每个满足 $\mu(S_0)=me$、$m>0$ 的平移遍历态，考察 $R^{-5/2}\sum_x f(x/R)(S_x-me)$ 在 $R\to\infty$ 全尺度的联合分布与混合矩。目标为 $N-1$ 个独立等幅横向高斯自由场（GFF）和零纵向场。协方差约定为 $a(-\Delta)^{-1}$，三维核为 $a/(4\pi\lVert x-y\rVert)$，另核 $m^2\le\beta a\le1$。若用归一化随机游走算子或改变计边方式，振幅和温度常数需要换算。

## 选引速查

| 范围 | 分类及临界唯一性 | 有序区间与连续性 | 有序相涨落 |
| --- | --- | --- | --- |
| $N=1$ | 所有温度的平移不变态为正负纯相的混合。临界点全体 Gibbs 态唯一。 | 三维最近邻的 $m^*$ 连续，端点为零，有序集合为开射线。 | 横向空间维数为零。正负相的截断二点相关指数衰减，给出本尺度的纵向均方零极限。没有可从横向协方差测出的 $a$。 |
| $N=2$ | 零场自由能对 $\beta$ 可微时，遍历态按旋转轨道分类。若 $m^*=0$，平移不变 Gibbs 态唯一且纯，所有 Gibbs 态具有旋转对称性。仅凭这些结论不能断言全体 Gibbs 态相同。 | 相关不等式保证有序集合是上区间。端点是否属于它须另证。核到的三维临界自发磁化为零的预印本带有附加假设。 | 在正外场趋零选出的有序态中，横向二点具有 $1/\lVert x\rVert$ 阶上下界。上下界仍未给出每个遍历态的精确共同振幅和联合高斯极限。 |
| $N\ge3$ | 充分高温全 Gibbs 唯一，充分低温每个方向均有磁化非零的遍历态。尚未从所列来源核得全温度的穷尽分类。 | 可得 $0<\beta_{\rm ord}<\infty$ 及充分低温有序。尚未核得任意有限 $N$ 的有序集合恰为开射线的结论、临界连续性或临界唯一性。 | 已有选态红外界、低温二点结果与 $\beta\to\infty$ 格点 GFF 极限。固定 $\beta$、任意有磁化遍历态、全尺度联合分布和全混合矩连同振幅双界，尚未核得完整覆盖。 |

## Gibbs 态与有序相存在

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`Georgii2011`](https://doi.org/10.1515/9783110250329) | Georgii，第 2 版，第 7、8、14 章，起页 114、140、289 | 极端 Gibbs 态、唯一性判据、平移遍历分解的通用背景。两种分解对应不同的凸集。 |
| [`FriedliVelenik2017`](https://www.unige.ch/~velenik/smbook/Infinite-Volume_Measures.pdf#page=24) | Friedli–Velenik，第 6 章，定理 6.31、6.58、[§6.10.2 定理 6.87 与其后说明](https://www.unige.ch/~velenik/smbook/Infinite-Volume_Measures.pdf#page=64) | Dobrushin 弱依赖条件给全 Gibbs 唯一，适用于有界有限程相互作用的充分高温区。紧自旋空间有唯一 DLR 极端分解。该定理未指定极端态由磁化向量刻画。 |
| [`GeorgiiHaggstromMaes2001`](https://www.math.lmu.de/~georgii/papers/ghm.pdf#page=12) | Georgii–Häggström–Maes，作者版 PDF 第 12 页 | 解释为何平移遍历 Gibbs 态一般未必是 DLR 纯态。适合说明分类命题额外要求的纯性。 |
| [`FrohlichSimonSpencer1976`](https://math.caltech.edu/SimonPapers/65.pdf#page=3) | Fröhlich–Simon–Spencer，定理 2.1–2.3，第 81 页，推论 2.5，第 84 页，[定理 3.1，第 85 页](https://math.caltech.edu/SimonPapers/65.pdf#page=7) | 周期体积的高斯支配和红外界。推论 2.5 对由相应有限体积极限取得且遍历的态给中心化界。定理 3.1 给 $d\ge3$、任意有限分量数的最近邻球面自旋充分低温长程序。 |
| [`Biskup2009`](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf#page=12) | Biskup，作者版定理 2.5，式 (2.27)–(2.29)，[定理 3.5，式 (3.24)–(3.25)](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf#page=20) | 压强单侧导数可由平移遍历态达到。取 $g=S_0\cdot e$，由旋转对称性得最大体磁化。在 $\beta>\beta_0$ 时，每个方向都有磁化非零的平移遍历态。$\beta_0$ 是充分条件。式 (3.1) 最近邻耦合取 $1/(2d)$。 |

若把源写成指数中的 $h\sum_x S_x\cdot e$，则 $m^*=\partial_h^+p(\beta,0)$。把源写成 $\beta h\sum_x S_x\cdot e$ 时右导数多出因子 $\beta$。这里对 $h$ 的导数与分类中对 $\beta$ 的可微性用途不同。

## Ising 模型

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`Dobrushin1973`](https://www.mathnet.ru/eng/tvp4317) | Dobrushin，俄文原刊 1972 年摘要，[英文译本 1973 年，第 582–600 页](https://doi.org/10.1137/1117073) | 三维充分低温共存线上有非平移不变界面态。即使平移不变态已经完全分类，也不能据此排除这类态。 |
| [`Bodineau2006`](https://arxiv.org/pdf/math/0409079v1#page=3) | Bodineau，v1 定理 2.1 及第 3–4 页的推论讨论 | $\beta\ne\beta_c$ 时自由与有线 FK 无穷连通概率相同。文中据此给出 $\beta>\beta_c$ 的正负相混合分类及非临界连续性。 |
| [`Raoufi2020`](https://arxiv.org/pdf/1710.07608v1#page=3) | Raoufi，v1 第 2–4 页，定理 1、推论 1 | 满足 Følner 条件的顶点传递图，铁磁耦合满足群不变、不可约、可和等条件 (C1)–(C4)。取立方格平移群，所有 $\beta\ge0$ 的平移不变态均为正负相的凸组合，二者在 DLR 意义下极端。推论 1 允许在临界点有例外。 |
| [`AizenmanDuminilCopinSidoravicius2015`](https://arxiv.org/pdf/1311.1937v3#page=6) | Aizenman–Duminil-Copin–Sidoravicius，v3 定理 1.2、第 6 页，[推论 1.4–1.5，第 8–9 页](https://arxiv.org/pdf/1311.1937v3#page=8) | 在其铁磁假设下，由自由态平均长程序消失推出临界磁化为零和全部 Gibbs 态唯一。三维最近邻具有反射正性，相关随机游走暂留，推论适用，得到全 $\beta$ 连续性。 |
| [`DuminilCopinGoswamiRaoufi2020`](https://arxiv.org/pdf/1808.00439v2#page=2) | Duminil-Copin–Goswami–Raoufi，v2 式 (1.3)，定理 1.1、引理 1.2、式 (1.6)，第 2–3 页 | $d\ge3$ 最近邻、$\beta>\beta_c$，正相的截断二点指数衰减，翻号给负相。引理控制分离自旋乘积的协方差。对紧支测试，$R^{-5/2}$ 中心化和的方差为 $O(R^{-2})$ 是推论。固定阶混合矩还需结合引理的聚类估计，原定理只陈述相关界。 |

## XY 模型的分类与磁化

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`BricmontFontaineLandau1977`](https://doi.org/10.1007/BF01614213) | Bricmont–Fontaine–Landau，[原文](https://www.academia.edu/3240977/On_the_uniqueness_of_the_equilibrium_state_for_plane_rotators) 第 283–285 页，定义、定理 2.1、推论 2.3、定理 3.1 与随后注记 | 文中 *phase* 定义为平移不变平衡态。若自发磁化 $M=0$，这样的态唯一且在全部 DLR 态中极端。固定同向边界的极限纯，磁化等于正外场趋零的 $M$，也等于压强对场的右导数。 |
| [`MessagerMiracleSolePfister1978`](https://doi.org/10.1007/BF01624786) | Messager–Miracle-Solé–Pfister，第 19 页摘要第 1 项 | 各向同性平面转子在自由能对外场可微时有唯一平移不变态。若此时 $h=0$，每个 Gibbs 态都在自旋旋转下不变。这一对称性未保证所有非平移不变态相同。 |
| [`Pfister1982`](https://doi.org/10.1007/BF01212175) | Pfister，[原文](https://www.researchgate.net/publication/38329300_Translation_invariant_equilibrium_states_of_ferromagnetic_Abelian_lattice_systems) 第 380–384 页，推论 4.3、命题 4.4、推论 4.5、其后注 4 | 规则点指零场自由能对 $\beta$ 可微。推论 4.3 将周期态置于命题 4.4 所需的集合，命题 4.4 给唯一轨道混合。三维最近邻平面转子的有磁化情形，极端平移不变态恰为同向纯态的旋转，方向由磁化向量确定。单引命题 4.4 时须保留其状态假设。 |
| [`FrohlichPfister1983`](https://doi.org/10.1007/BF01214657) | Fröhlich–Pfister，第 303 页摘要 | 零场经典 XY 在上述可微温度有唯一平移不变态或按 $SO(2)$ 标记的极端相，例外至多可数。关于周期态和界面的结果不排除任意非周期边界产生其他态。 |
| [`MaesShlosman2011`](https://arxiv.org/pdf/1107.0370v1#page=11) | Maes–Shlosman，[刊本第 1245 页](https://doi.org/10.1007/s10955-011-0325-5)，v1 第 11 页，定理 7 后注 1 | 静态 XY 的旁注把平移且旋转不变态对所有 $\beta$ 的唯一性列为当时的预期。只作历史范围说明，不能用驱动模型的定理代替平衡态分类。 |

### 有序区间与端点

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`Ginibre1970`](https://doi.org/10.1007/BF01646537) | Ginibre，第 310–328 页，摘要明确列入平面转子 | 铁磁 Ising 和平面转子相关不等式的原始来源。结合固定同向边界及其极限，可对 XY 的 $m^*$ 使用单调性。 |
| [`BenassiLeesUeltschi2017`](https://arxiv.org/pdf/1611.06019v1#page=3) | Benassi–Lees–Ueltschi，v1 §1，定理 1.1、推论 1.2、定理 1.3 的经典部分 | 给定分量的耦合导数与共同温度导数须区分。定理 1.3 在文中分量耦合条件下给 $\beta$ 的单调性。对带边界的自发磁化再配合固定边界极限。 |
| [`PeledSpinka2019`](https://arxiv.org/pdf/1708.00058v3#page=13) | Peled–Spinka，v3 §2.3，定理 2.3，式 (11) | 有限图任意非负耦合，分量数为 1 或 2 时，两自旋内积对各条边耦合单调。同向固定边界可用一个共同辅助自旋表示。文中讨论了向更高分量数推广的困难。 |
| [`Zhou2025`](https://arxiv.org/pdf/2503.08488v1#page=7) | **预印本**，论文署名 Zhou Gang，v1 式 (1.2)、(1.6)、(1.10)、(2.1)，定理 2.1、假设 2.2，第 7 页，[定理 2.3，第 9 页](https://arxiv.org/pdf/2503.08488v1#page=9) | 三维最近邻 XY。定理 2.1 是临界自由边界态大盒平均自旋的均方趋零。定理 2.3 的正边界磁化为零依赖假设 2.2，即临界自由和正边界无限有向图中每条指定边几乎必然属于某个有限回路。文中按有序对求和，最近邻 $J_{kl}=1/6$。 |
| [`DAlimonteLammers2026`](https://arxiv.org/pdf/2603.28734v2#page=4) | **预印本**，D’Alimonte–Lammers，v2 §1.5、定义 2.1 与定理 2.2，第 4–5 页 | 各维 XY 在指定无序区间内的自由能解析性。其 $\beta_c$ 以同向边界在中心诱导的磁化随盒宽指数衰减定义。不能直接换成 $\beta_{\rm ord}$，也未由解析性得到端点连续。 |
| [`Graham2026`](https://hexagonmath.org/pdf/2612.03136v1#page=2) | **预印本**，Graham，Hexagon 2612.03136v1，[Zenodo v2](https://doi.org/10.5281/zenodo.25305585)，2026-12-16，第 1–2 页，定理 1 | 作者陈述 $d\ge5$ 时自由二点指数衰减阈值 $\beta_{\exp}$ 等于定向边界的磁化阈值 $\beta_m$。第 2 页另列 $d=3,4$ 及端点连续性。文中说明有部分形式化，未据此视为三维结论或整篇机器核验。 |

**可直接合用的结论。** 对 XY，定向边界的磁化等于体磁化上确界，结合上述单调性、充分高温唯一与充分低温有序，得

$$
(\beta_{\rm ord},\infty)\subseteq\mathcal O\subseteq[\beta_{\rm ord},\infty).
$$

要去掉左端点，需要 $m^*(\beta_{\rm ord})=0$。自由态平均长程序为零、阈值相等、端点磁化为零以及所有温度的磁化连续性是四个不同陈述。

## 高分量相关不等式

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`Dunlop1976`](https://doi.org/10.1007/BF01608730) | Dunlop，第 247–256 页，摘要。式 (1.6) 的范围另参 Tomar §1.2 | 三、四分量模型的分量相关不等式，以及平行、横向相关的比较。不能直接当作两个完整自旋内积的协方差非负。 |
| [`KunzPfisterVuillermot1976`](https://doi.org/10.1088/0305-4470/9/10/019) | Kunz–Pfister–Vuillermot，第 1673–1683 页，摘要及 §3 的分量假设 | 分量有指定耦合与场的经典向量模型，包括各向异性 XY、Heisenberg 情形。引用到各向同性模型时需逐项核验分量与场。 |
| [`Sylvester1980`](https://doi.org/10.1007/BF01198120) | Sylvester，第 105 页摘要 | 对每个 $N\ge3$，有图使 Ginibre 所用的环路群正定性失效。原文明确区分这一反例与 Griffiths 不等式本身。 |
| [`Simon1984`](https://math.caltech.edu/SimonPapers/R27.pdf#page=6) | Simon，问题 5C，式 (5.3)，第 432 页 | 对三分量经典 Heisenberg 模型提出两组自旋内积乘积的相关正性问题。单对内积的协方差只是特例。 |
| [`Campbell2001`](https://doi.org/10.1007/s002200100380) | Campbell，第 99–111 页，原文摘要及定理 2(ii) 的勘误记录 | 原摘要声称任意图能量正相关。引用历史时应和下一条成对引用，不能单引作一般定理。 |
| [`Campbell2002`](https://doi.org/10.1007/s002200100578) | Campbell 原文的正式勘误，第 451–452 页。出版社核到书目，具体内容据 Tomar §1.2、附录 C | 勘误涉及引理 1 的论证及定理 2(ii)。Tomar 检查的是旧预印本中的引理恒等式。证明失效不能用来断言三维最近邻磁化不单调。 |
| [`Tomar2026`](https://hexagonmath.org/pdf/2611.01234v2#page=2) | **预印本**，Tomar，Hexagon 2611.01234v2，[Zenodo v5](https://doi.org/10.5281/zenodo.24652409)，2026-11-29，§1.2，定理 1.1–1.4，第 2–4 页、附录 C | 结果包括 $N=3$ 在补入待测两对边后无 $W_4$ 子式的图，以及 $N=3,4$ 均匀耦合的 $P_3\times P_n$ 条带。其余条款也有限图条件。不能据此得到完整立方晶格的一般结论。 |

**撤稿提示。** Benjamin Lees 的 [arXiv:2205.12928v3](https://arxiv.org/abs/2205.12928v3) 于 2026-03-31 撤回，作者指出证明中的映射存在问题，未列入 BibTeX。上述有限图正相关问题比单一晶格、均匀耦合下有序集合为上区间更强。前者的进展或困难不能单独判定后者。

## Goldstone 涨落

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`BricmontEtAl1981`](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_188.pdf#page=20) | Bricmont–Fontaine–Lebowitz–Lieb–Spencer，§II 第 546–548 页，定理 1，[§V 第 564–565 页无编号定理 (a)、(b)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_188.pdf#page=20) | $N=2$，周期盒先取热力学极限，再令选向外场降至零。定理 1 给低温渐近展开。§V 在 $d\ge3$ 且有自发磁化时给横向二点上下界，在三维分别为 $c_2m^2/(\beta\lVert x\rVert_1)$ 和 $c_1/(\beta\lVert x\rVert_1)$。纵向截断二点在三维的下界为距离的负二次阶，上界为负一次阶。常数界不能直接读出比值极限。 |
| [`BalabanOCarroll1999`](https://doi.org/10.1007/s002200050510) | Bałaban–O’Carroll，[第 493–520 页](https://scholarship.libraries.rutgers.edu/esploro/outputs/journalArticle/Low-Temperature-Properties-for-Correlation-Functions/991031665262004646)，[出版社摘要](https://link.springer.com/article/10.1007/s002200050510)及 [Rutgers 作者库摘要](https://www.researchwithrutgers.org/en/publications/low-temperature-properties-for-correlation-functions-in-classical/) | $d\ge3$、$N\ge2$ 的低温向量模型，热力学极限后令定向钉扎参数 $v\downarrow0$。摘要给横向二点的格林函数主项、混合二点消失和纵向截断余项。公开摘要的径向参数 $\lambda$ 和余项上标有排版缺失，未核清严格单位球面端点及常数，故只作邻近二点结果引用。 |
| [`GiulianiOtt2025`](https://arxiv.org/pdf/2302.07299v1#page=3) | Giuliani–Ott，刊于 2025 年。v1 §§1.1–1.3，第 2–4 页，命题 1.2，式 (5)–(6)，定理 1.3、推论 1.4–1.5 | $d\ge3$、$N\ge2$ 的单位自旋。先取周期有场体积的聚点，再沿压强可微的正外场趋零取聚点。命题 1.2 给该选态的中心化高斯上界。定理 1.3 给有限次矩低温渐近展开，推论 1.5 给 $\sqrt{\beta}$ 倍横向自旋在 $\beta\to\infty$ 时依分布趋向独立的格点 GFF。 |

**振幅的引用边界。** 红外上界、两侧幂次界、二点的精确首项和所有阶混合矩收敛是不同层次。前两者可用于解释 $R^{-5/2}$ 的选取。若引用完整 $m^2\le\beta a\le1$，还要核实同一归一化、同一态的下界，及极限协方差确实由单个 $a$ 描述。上表未核得将这些条件与全尺度联合极限一并给出的定理。

### 相邻模型与极限

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`DarioWu2024`](https://smf.emath.fr/system/files/filepdf/smf_ast_447.pdf#page=12) | Dario–Wu，Astérisque 447，§1.1，第 1–5 页，定理 1、式 (1.1.9)–(1.1.10)、注 1.1.3 | $d\ge3$、充分低温、固定零角边界选态的 Villain 模型，横向二点和自旋内积相关给出 $r^{2-d}$ 项与幂次更小的余项。这里使用周期高斯权重，与普通 XY 的余弦相互作用有别。 |
| [`AruKorzhenkova2026`](https://ahl.centre-mersenne.org/item/10.5802/ahl.281.pdf#page=5) | Aru–Korzhenkova，刊本第 1003–1004 页，定理 1.2、推论 1.3 | 周期环面、半径 $\sqrt N$ 的自旋。对固定有限个分量先取 $N\to\infty$，再取体积趋于无穷的局部分布极限。有序区出现格点 GFF 加独立的空间常值高斯项。定理 1.1 另论全局球面约束模型。 |
| [`JiangHouLi2026`](https://arxiv.org/pdf/2611.14570v1#page=4) | **预印本**，Jiang–Hou–Li，v1 §2 式 (1)–(5)，定理 2.1、2.3、推论 2.4–2.5 | $d\ge3$，半径 $\sqrt N$，周期零场，固定空间窗口，允许正的各向异性耦合。给出分量数和体积变大时的 Wasserstein 误差，以及对周期聚点的结论。有序区仍保留常值高斯模。 |

### 物理预期与数值检验

| 引用键 | 原文定位 | 可支持的陈述与限制 |
| --- | --- | --- |
| [`PatashinskiiPokrovskii1973`](https://jetp.ras.ru/cgi-bin/dn/e_037_04_0733.pdf#page=3) | Patashinskii–Pokrovskii，第 735 页，式 (23)–(26) | 由长波涨落近似保持序参量模长，讨论纵向相关与横向四点、二点之间的关系。纵向在横向尺度上消失与纵向仍有次阶长程涨落可以并存。 |
| [`EngelsVogt2010`](https://arxiv.org/pdf/0911.1939v1#page=7) | Engels–Vogt，v1 §§2.3–2.4，式 (39)–(50)，尤其第 7–8 页 | 明示自由横向场假设并据此得到纵向相关与横向相关平方的关系。文章用三维 $O(4)$ 模型做数值研究，适合引用物理动机与数值比较。 |
