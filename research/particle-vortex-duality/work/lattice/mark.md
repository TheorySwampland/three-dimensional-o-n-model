# 深 Higgs 展开中一批稀疏的曲率标记

**研究推导，待复核。** 目标是[余项识别的输入 T](residual.md#输入和结论)。以下按 Goldstein–Guevara 的固定证明版接续，给出从两个标记换成任意有限个疏离标记的纸面推导。没有编译修改版 Lean。现有 [GasExpansion](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L2802-L2821) 只要求两个标记的三个比值，单独引用该命题不足以推出 (T)。

## 所用版本和量词

沿用[原格参数](maxwell.md)，先固定 $\kappa>0$，再按 GG 证明选足够小的 $\delta_0$ 和足够大的 $\ell$。令 $L=5^N M$ 为细环面边长，$M$ 是粗环面边长，$N\ge1$。取证明中由无去除区的流选出的 $\mu_c(N,M)$ 和
$$
              \delta m(N,L)=2\mu_c(N,M)g^2 .
$$
见 [GoodEx 的构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L279-L309)。只在构造所取充分大的 $M$、$50M_1\mid M$ 上使用。$\mu_c$ 的存在和选择都先于观测盒，以下不借助任意一组满足主定理的反项。

对有界可测曲率函数 $U_1,\ldots,U_k$，$k\ge2$，用每个至多占 $v$ 个粗块的立方盒，要求所读细面连同其顶点在盒中。粗盒两两间距至少一个固定 $D_0$，可依赖 $\ell$ 和 $\delta_0$。把端点取整和容纳面角所需的一层计入盒子。所得推导为
$$
 \left|\operatorname{cum}_{\rm G}(U_1,\ldots,U_k)\right|
 \le \left(C\exp(C v 5^{6N})\right)^k \prod_i\|U_i\|_\infty
       \sum_{T\ {\rm tree}}\prod_{ij\in T} e^{-m d_{ij}} ,            \tag{1}
$$
$d_{ij}$ 是粗块的周期最大范数距离，$C,m>0$ 不依赖 $M,N,k,v$。只需证明 $\|U_i\|_\infty\le1$ 的情形。使用的气体参数下面都先于 $N,M,k,v$ 选定。

## 抽象气体层已有任意阶

在 [ShipGas.Good](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L1349-L1375) 中，标记集已是任意 $\mathrm{Fin}\ k$。除了这些标记，有限集合中的单元称 piece。每个 piece 有支撑、可去除的标签、非负价格及连接支撑的图长。把所选 pieces 及标记按支撑间距分成簇，每簇的函数可依赖整簇。$Z_B$ 表示恰好放入 $B$ 中的标记而对所有 pieces 求和后的高斯积分。所需条件是正定型的一致谱界与逆核衰减、支撑非空且标记支撑互离、簇的增大协方差下绝对积分至多为各项价格的积，以及每个粗块处的加权 piece 价格总和足够小。

给定这个类的五个参数，由 [exists_num](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L2228-L2232) 选择拼接距离、所需价格小量和树界的常数，它们与 $k$ 无关。用 [ZBJ_up](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L1297-L1303) 和 [logCoeff_plain](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/ShipMain.lean#L1995-L2020)，如果一份这样的气体满足
$$
          Z_B/Z_\varnothing=E_{\rm G}\prod_{i\in B} U_i
                     \qquad (B\subseteq\{1,\ldots,k\}),             \tag{2}
$$
则累积量有树界，每个标记的因子为 $C e^{4\alpha v}c_i$，$c_i$ 是其价格。确实 [logCoeffJ](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/PJ323E/R1_PJ301_v2.lean#L22604-L22608) 是对全部分拆 $\pi$ 取 $(-1)^{|\pi|-1}(|\pi|-1)!$ 的矩乘积和，[treeSum](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/RecB/GenP1663/BprimeT.lean#L87-L89) 对简单标号树每棵计一次。每粗块有四个标签，故得 $4\alpha v$。下文要补的是原格到同一份 (2)，不能分别为不同分拆选择互不相干的气体。

## 从原格放入有限标记集

对照 [GG 原稿第 5、7、9、10 节](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/paper/mass_gap_abelian_higgs_3d.pdf#page=17)。只将观测盒的索引集换成 $\mathcal I=\{1,\ldots,k\}$。下列步骤解释为什么普通区的解析估计不需要随 $k$ 改常数，以及哪里要改计数。

**盒与结构。** 对每个 $i$ 取细盒 $B_i$，粗像 $T_i$ 非空、最近邻连通且互离。[几何数据](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrc.lean#L184-L202) 逐盒要求这些条件，分隔见 [GeomB](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCmp.lean#L22-L26)。用同一铺砌和同一 $\mu_c$，构造中最后把第零盒与第一盒的分离改为每一对的分离即可，见 [goodEx 后段](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L319-L376)。对每个子集 $B\subseteq\mathcal I$，初始去除区放 $\bigcup_{i\in B} B_i$，在所有 $B$ 上共用下面的组件表。各层的检测、扩张、取像和再去除规则不读取盒编号；它们读取的是此前去除区的并。每个活动盒从最细层即被保留，$U_i$ 只读其保留变量。

具体说，将[原始数据 Dat](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperDatF.lean#L24-L69)的最后一项换成 $\mathcal I$。初层按盒取并，此后足迹递推中的取像和膨胀对并可分配。因此每一层仍是各数据足迹的并。按足迹间距 $\le r$ 连出组件，其中 $r$ 为 GG 的固定粗格分隔参数。每个盒的足迹自身连通，故整个盒标记落在唯一一个组件内。不同组件相隔超过 $r$，原来的局部检测在它们间分别进行。反向合并时，按原有层级取检测表、失败标签和标记集合的并，因分离而没有额外检测跨两个组件。这样[结构分解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperStrcProof.lean#L875)中的一次二分仍成立，分到一侧的盒集就是粗像落在该侧的所有编号。递归分割给出有且仅有一个组件族。组件族中各标记集合不交，其并即 $B$。

**共同的积分。** 在每个组件 $c$ 的保留变量上，将原始权乘
$$
                       \prod_{i\in I(c)} U_i(F|_{B_i}) .
$$
[原来的这一因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L67-L85)已经写成乘积。对固定结构先做普通区的平均和变量代换时，它完全在外面，既不进入极小化方程，也不进入对保留区外标签的有限差分。对原格整数面的闭合约束，仍用第 5.3 节的逐立方体分解，每个需保留的约束只属于一个组件。第 6 节的局部展开和第 8 节的余项及连接项只以分离的组件族、保留变量及其窗口为输入。普通区边界是所有这些组件的并，层内归纳与原证明相同。这里不把 $k$ 个盒包进一个大盒。

用 [Theorem B 的簇函数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperS5.lean#L156-L201)，一簇内的标记集必须等于该簇所有组件的 $I(c)$ 之并。每个标记支撑包含在它的组件内，故此条件可在各簇内独立检查。余下条件仍是分离、余项避开组件、连接项的选点落在不同组件以及失败因子避开主体。把各项指数展开为一加增量，在各主体外把窗口展开为一加缺损。合法选择和完整结构中展开出来的项一一对应，且各簇的保留变量互不相交。乘回 $\prod_{i\in B}U_i$ 时不产生额外项。总归一因子只涉及无去除区的常数和高斯行列式，与 $B$ 无关。故对所有 $B$ 同时得到 (2)。此处用到的是[保留变量与积分的推导](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperMain.lean#L28-L34)中对固定结构的公式，标记数的改变只在初始并与可提出的有限乘积出现。

## 价格和不依赖标记数的求和

**每族的积分。** 沿第 9 节对保留变量取绝对值，先提出全部 $\|U_i\|_\infty\le1$。每个盒作为没有能量收益的初始数据保留。细层可去掉盒内整数面的闭合限制，留下逐面高斯和；径向积分用逐点四次势支付质量反项。下层深处和边缘的估计只在相应的去除区和扩大区上按点计费。若重叠，用并的大小至多为各大小之和。因而盒数进入积分价格的唯一额外项是每盒的成本之和。更明确地，[ThmC0 的积分上界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThCG.lean#L120-L135)中，第一因子是各组件所含标记的范数乘积，指数中的负项来自普通检测和失败标签；正项 $C_t^{12}\,\mathrm{costF}$ 只用了各层去除点、保留点和粗层扩张区的个数。把多个盒放入，并不改变作为并集的这些量的定义。按[逐数据成本](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriB.lean#L27-L110)将它们分配到全体数据，对每个盒用 [B_cst](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriC.lean#L296-L310) 的单盒界。此项至多为常数乘 $v125^N(\ell+O(N))^{11}$，与其它盒无关。

**把每盒当作一个带小价格的数据。** 采用 [pay 的选择](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriD.lean#L125-L141)。$S_i$ 是盒数据的粗足迹再扩大 $40r$，$K_1,\varepsilon$ 是该处的形状权指数和小量。给每个盒数据分派
$$
       a_i=\frac{\varepsilon}{4(2r+3)^3}
                       e^{-(K_1+1)(r+1)|S_i|},\qquad
       c_i=\exp(e^\ell v125^{2N}).
$$
单盒成本的指数至多 $a_i c_i$，普通数据价格沿用原值。$c_i$ 放在标记本身，$a_i$ 留在组件价格。由 [B_foot](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriC.lean#L280-L294)，$S_i$ 在 $T_i$ 的 $R_0+\rho_w+40r$ 邻域内，$R_0=60\,\mathrm{rh}(1)$，这三个半径在固定 $\ell$ 后都与 $N$ 无关。取 $D_0>2(R_0+\rho_w+40r)$，则所有 $S_i$ 两两不交。

**关键计数。** 在[原格每块的求和](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriE.lean#L201-L222)中，原来把两个盒的上界相加。现在对每个粗块 $z$ 直接用
$$
 \sum_{i:z\in S_i} a_i e^{(K_1+1)(r+1)|S_i|}
                        \le\frac{\varepsilon}{4(2r+3)^3} .
$$
因此所有层检测及失败标签的和连同此项仍不超过 $\varepsilon/(2r+3)^3$。一个含很多标记的组件可能由其它数据把这些盒连起来，不能忽略。将**所有**数据放入[任意有限数据型的 shapeSum](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperShpProof.lean#L250)，以上每块的小量、足迹连通和支撑包含已足够。每个组件由数据集确定，取数据小价格的乘积，连接图长度至多为 $r$ 乘各数据扩大支撑大小之和，所得每块处的加权价格和与原来相同。标记权在每个组件内各计一次，且组件间不重复。这给[原有组件价格论证](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPriceProof.lean#L120-L166)所需的全部界，不产生 $k!$ 或体积损失。

**合成。** 第 10 节的密度比较只依赖组件上的标签数与缺损数。组件大小的额外指数已在 $K_1$ 中支付，其余 pieces 的价格和与标记无关。由此得到上述 $\mathrm{Good}$ 条件，且标记自身的支撑就是 $T_i$。用抽象气体的树界，代入 $125^{2N}=5^{6N}$ 即得 (1)。

## 同一次参数选择

若同时使用四点见证，可在 [uniformNGv_of 的参数合成](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperNGv.lean#L61-L102)中，将为隙与四点选用的小量 $\tau$ 再与上述抽象树界所需的小量取最小值，随后才选 $\ell$ 的下界。多标记中加进的间距 $D_0$ 在固定 $\ell$ 后取，数量和粗盒体积不进入 $\tau$。同一 $\mu_c$ 同时用于原先的两标记、四点估计和上述稀疏族。之后只在证明所选热力学族的子列上调用四点结论。这不是对其它反项或所有热力学族的四点断言。

这次延伸依赖第 5–10 节的构造和数值估计可按以上办法随标记集推广。若只采纳逐字形式化的原格量词，则保留 (T) 为外加条件，[低相对熵推论](residual.md)及不依赖 (T) 的[卷积对应](convolution.md)、[余项分解](separation.md)仍可分开使用。
