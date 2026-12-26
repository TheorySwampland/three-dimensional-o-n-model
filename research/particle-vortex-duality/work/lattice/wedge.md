# 中性真空的楔对偶和局部对偶网

**研究推导，待复核。** 固定 GG 配平点。用[全部整数点词与实时间中性观测](localization.md)，$\mathcal H$ 为全空间，$\mathfrak A(O)$ 由实线性磁通及热场的酉群生成。真空循环空间
$$
             \mathcal H_{\rm vac}
                  =\overline{\mathfrak A(\mathbb R^{1+2})\Omega}
$$
是 $\mathcal H_0^{\rm pt}$ 的一个子空间。以 $\mathfrak A_v(O)$ 表 $\mathfrak A(O)$ 在此上的限制。对有开类空补的区域，这个限制由[外部忠实性](localization.md#整个外部)及[精确类空交换](spacelike.md#结论)为正规同构。特别各个有界区域的代数可以在两种空间内相认。

## 结论

在 $\mathcal H_{\rm vac}$ 上，$\mathfrak A_v$ 有真空正能 Poincaré 协变性。对任意楔 $W$，$W'$ 为开类空补，
$$
                       \mathfrak A_v(W)'=\mathfrak A_v(W').
\tag{1}
$$
每一楔代数都是 $\mathrm{III}_1$ 型因子。对开双锥 $D$，定义
$$
             \mathfrak B(D)=\mathfrak A_v(D')'.
$$
在一般开区以所有内置双锥的 $\mathfrak B$ 生成相应代数。得到局域的对偶网
$$
           \mathfrak A_v(D)\subset\mathfrak B(D),\quad
           \mathfrak B(D')'=\mathfrak B(D),\qquad
           \mathfrak B(W)=\mathfrak A_v(W).
\tag{2}
$$
其中的交换子都在 $\mathcal H_{\rm vac}$ 中取。下文只需直立开双锥
$D=\{(t,x): |t-t_0|+|x-x_0|<R\}$ 和它们的平移、空间旋转。在这些有界双锥中，$\mathfrak B(D)$ 的每个非零角代数都有[全部模谱](modular.md#适用的代数)，尚未判为因子。


## 识别中性真空

先将 $\mathcal H_{\rm vac}$ 和[热磁联合 Wightman 重构](../diagonal/scalar.md#应用于标量及实时间)的空间相认。约定时间、空间磁通分量的 Wick 常数同[实时间域](real.md#从空板撤去到有限能带)，与[纯磁通页](../diagonal/spectrum.md#实时间流)相差的整体负号一并用于所有分量。

在 $\mathcal H$ 中只取热场磁流多项式作用真空的闭张成。它等于 $\mathcal H_{\rm vac}$。一方面，对各个酉群逐次对参数求差商可得所有多项式，由[共同域上的整级数](real.md#线性场的指数)即可。另一方面，从最右算子起用整级数在共同域拓扑中逼近，得到反向包含。两边均可只取时空同时紧支的 Gevrey 测试，固定阶 $1<\beta<2$。确实对原允许的紧支测试可先按空间卷积逼近，时间导数界在稍大常数上仍收敛，因而各实酉生成元在共同的本质自伴核心上收敛，得到酉群的强收敛。空间切口可预留在给定开区内。

用[带间界 (3)、(6)](real.md#共同的实时间测试域)，中性线性场也可在 $\bigcap_k\operatorname{Dom}(1+H)^k$ 上以通常 Schwartz 测试相乘。对每一项，重复任意固定阶时间分部积分即可，带差有任意多项式下降，带号付一次平方根。真空词分布温和，任意一次实时间的前向插入在严格正的相邻虚时间间隔下由绝对收敛的带和确定，等于原欧氏分时配对。该配对由[连续联合律及全旋转](../diagonal/scalar.md#结论)确定。故由能量正谱管域延拓的唯一性，真空 Wightman 函数与该页的重构相同。对紧支通常平滑测试，Gevrey 卷积给光滑拓扑逼近。按真空词的 Gram 型得到酉同构，恢复平移与连通 Lorentz 群对场的标准标量、向量作用。此处只用了无点单极的词。


时空同时 Gevrey 的类在实 Lorentz 变换下保持。对其生成元，在上述 Gevrey 场词域上的向量都是整向量，故本质自伴，场的协变性传给实际酉群。各非空开集的真空循环性由[开集延拓](cyclic.md#任意实时间开集)在中性多项式上重复即得。具体只需把室内测试逐枚独立平移，再作有限 Gevrey 分割，恢复所有中性词，差商给局部酉代数的循环性。每个具有非空开类空补的局部代数还由局域性有真空分离性。

## 楔上的模群

使用[有序实词的 Bisognano–Wichmann 证明](../../../ising-to-o-n/work/xy-cft/action/pair.md#有序词的实闭包)，这里列出所需的标号修改。取 $W=\{x_1>|t|\}$，正快度 $s$ 把 $t+x_1$ 乘 $e^s$，推进写作 $V(s)=e^{isK}$。在正 Euclidean 时间的中性准备上，令 $\Theta$ 为复共轭并反射空间坐标 $x_1$，磁流按轴向量反射。它是反酉对合且在实时间把 $(t,x_1,x_2)$ 换为 $(-t,-x_1,x_2)$。热场分量作用为一，磁流分量为
$$
      \operatorname{diag}(-1,1,-1)\operatorname{diag}(1,-1,-1)
                     =\operatorname{diag}(-1,-1,1) .
$$
第二个因子来自复共轭翻转空间磁流的 Wick 常数。恰为复快度 $i\pi$ 的向量矩阵。由场协变性 $\Theta$ 与 $V(s)$ 对易。

取实窗词作用真空，首点相对于原点、各相邻点相对于前一点严格在右楔。每个词因严格类空而形式自伴，其向量属于 $\overline{\mathfrak A_v(W)_{\rm sa}\Omega}$，只需用相互对易的自伴生成元的有界截断逼近。两边的这种词复张成都稠密，可先按每个词长在指定的一组开小盒取测试，独立实平移延拓如上。它们在实推进下不变。


对这样的右楔词向量 $\psi$，$V(s)\psi$ 全纯延到 $0<\Im s<\pi$，上边值是 $V(\Re s)\Theta\psi$。各个相邻差的虚部为 $\sin(\Im s)$ 乘一份严格未来类时向量，向量标号只额外乘解析的有限维矩阵。连续到两边按上述[正谱管中的实窗边值](../../../ising-to-o-n/work/xy-cft/action/pair.md#有序词的实闭包)，温和性已说明。截 $K$ 的有界谱段再撤去得 $e^{-\pi K}\psi=\Theta\psi$。左楔用 $-K$。

令 $S=\Theta e^{-\pi K}$。右楔这些向量的复线性包是 $S$ 的图核心，因为该包在实推进下不变且稠密，任一图向量可先经推进的窄高斯卷积逼近；卷积把 Hilbert 范数有界地送到图范数，可在输入上用稠密包，再在输出上用推进 Riemann 和。于是右楔实包闭合为 $\operatorname{Fix}S$，左楔为 $\operatorname{Fix}S^*$。二者互为辛补，由实局域性已等于两个楔代数自伴部分作用真空的实闭包。故 $S$ 是右楔代数的真空 Tomita 算子。由[Tomita 定理，Hiai 定理 2.2](https://arxiv.org/pdf/2004.02383#page=11)，
$$
       \mathfrak A_v(W)'=\Theta\mathfrak A_v(W)\Theta
                    =\mathfrak A_v(W'),\qquad
                     \Delta_W^{-is/(2\pi)}=V(s).
$$
对其它楔用 Poincaré 协变性。[坐标楔的因子性](localization.md#楔区是因子)亦随之转到所有楔。这里求的是中性真空上的模算子，并未把它认成[带点词的实子空间推进](boost.md#楔区的实子空间)在全空间的作用。


## 对偶网

在任意开集内，$\mathfrak A_v$ 由所有内置的直立双锥生成。对重叠的测试分割后，指数可由 Trotter 乘积逼近，所需实线性组合及有限子和均有同一整向量核心。以下 (2) 以直立双锥作为指标。若 $D\subset W$，由 $W'\subset D'$ 和 (1)，
$$
                       \mathfrak B(D)\subset\mathfrak A_v(W).
$$
两个严格类空分离的直立双锥分别包含在相反楔内。事实上两空间中心距至少为两半径及时间中心距之和，取中心连线作空间法向、两时间中心间任一时刻为楔棱时间即可。由此有 $\mathfrak B$ 的局域性。结合 $\mathfrak A_v(D)\subset\mathfrak B(D)$ 与开集生成性，即得 (2)。对于任一双锥，其代数及原中性代数均有分离循环真空。

最后将双锥平移，使原点为其等时圆边界的一点，正 $x_1$ 指向圆心。给任意固定的 $x_1>|t|$ 内紧集，充分缩小后落在该双锥内；相反楔落在双锥的开类空补中。因此 $\mathfrak A_v(D)$ 及 $\mathfrak B(D)$ 均适用[两侧缩放测试](modular.md#适用的代数)。$\mathcal H_{\rm vac}$ 限制下短距乘积公式仍有效。任意双锥都可用中性真空的空间旋转转到这份几何。因而两者均为 III 型，任何非零投影截得的角代数的每个忠实正规态都有全部模谱。

在整个时空上，$\mathfrak A_v$ 生成 $B(\mathcal H_{\rm vac})$。确实若 $X$ 交换全部生成元，取任一有界观测 $A$，则
$$
       (\Omega,X e^{itH}A\Omega)
                        =(\Omega,A e^{-itH}X\Omega).
$$
两边的时间频谱仅在零可能相交，故恒为 $(\Omega,A\Omega)(\Omega,X\Omega)$，用真空唯一性和循环性即得 $X$ 为常数。相同结论也对 $\mathfrak B$ 成立。
