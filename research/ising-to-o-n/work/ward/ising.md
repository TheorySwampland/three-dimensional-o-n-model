# 从 Ising II 的格点报告得到连续后验屏蔽

以下给出[原始报告的局域得分路线](../ising-iii/plateau/raw.md)在三维临界自由 Ising 中所需的后验输入。采用 Ising II 的实际格点单壳估计，另证明连续化步骤。目标是给定环带内有噪连续磁场以后，对两端**完整真实磁记录**的条件律作估计。取得真磁空间的 Markov 分隔时也不预设这个分隔已从格点极限保留。

本节采用[已知 Ising 结果的固定源码版本](../../input/README.md)。这里只用 Ising II 及其格点输入，不调用 Ising III 的应力定理。下面没有将任意实外场下的二值自旋估计推广到 XY。

## 结论

取 Ising II 的全格距极限，以轴向单位将二点函数定为 $|x-y|^{-2\Delta}$，记
$$
\gamma=3/2-\Delta,\qquad Y_h=\Phi+h^\gamma W,\qquad h>0.
$$
令 $W$ 为独立标准白噪声。$B_r$ 是欧氏球，$Q_r$ 是半边长 $r$ 的开立方体。把 $Y_h$ 在 $A$ 上的全部记录记 $Y_A$。给定它以后，令 $p(E,F)$ 表示 $I$、$O$ 上两个磁事件的联合条件概率。定义
$$
q(Y_A)=\inf\left\{c\ge0:
  p(E,F)p(E',F')\le e^c p(E,F')p(E',F)
   \ \text{对一切 }E,E',F,F'\right\}.
\tag{1}
$$
可在两端各取可数生成事件代数，先对这些事件取同时版本，再用单调类得到所有事件。退化概率用乘积不等式，不作除零约定。

* 取 $A=B_{8r}\setminus\overline B_r$、$I=B_{2r}$、$O=\overline B_{8r}^c$。对任意 $N>0$，有
$$
E q(Y_A)\le C_N (h/r)^N .
\tag{2}
$$
* 对任意固定 $0<a<b$，取 $A=Q_{br}\setminus\overline Q_{ar}$、$I=Q_{ar}$、$O=\overline Q_{br}^c$，也有 (2)，常数另依赖 $a,b$。上述两类还可在 $A$ 中把报告强度乘以一个有固定正上下界的可测因子。
* 真实磁场在任意正宽度的立方壳、平板和圆球环带有 Markov 分隔。任意两个尺度与距离比固定的分离域，若其中之一有界，则完整记录的联合律相对边际乘积有统一比值上界。

这里 $I$ 与 $A$ 可以重叠。尤其第一项包含起始环带已经被报告的情形。取 $E'$ 或 $F'$ 为全集并交换次序可见，(1) 给出对乘积边际的上下界 $e^{\pm q}$。于是 (2) 直接强于[单壳条件 (B)](../ising-iii/plateau/filter.md#单向核)及[赔率比屏蔽](../ising-iii/plateau/screen.md#条件)要求的定性极限。

## 格点输入及归一

记格步数 $L\to\infty$，格距 $1/L$，$G_j$ 为零场自由临界态上距原点 $j$ 格的轴向二点函数。格胞场为
$$
\phi_L(x)=G_L^{-1/2}\sigma_{[Lx]} .
$$
采用平移一致的半开格胞。由[全格距轴向比值与维数](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/TwoPoint/Full.lean#L51)，$1/2<\Delta<3/4$，$G_{\lfloor sL\rfloor}/G_L\to s^{-2\Delta}$ 对每个固定 $s>0$ 成立，轴向采样的其余方向也有紧集上一致的局部极限。该归一与测试标准差归一只差一个趋于固定正数的因子。不用 $G_L L^{2\Delta}$ 有正有限极限。

取 [Screening 中的 exists_band_decay](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/Screening.lean#L20)。以下是实际使用的特例。

* 在有限自由图 $D$ 中有以 $o$ 为心、格半径 $R$ 的完整立方体。格半径 $r_0<R$，边距 $d$，满足 $r_0+4d\le R\le k d$，$k$ 固定正整数。$d$ 和观测尺度 $\ell$ 超过固定下限。
* 模型及输入取同一个图、同一组正交报告向量 $v_i$，两观测尺度都取 $\ell$。[PairedInput.of_matched](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/PairedInput.lean#L51)给 $M=1$。输入律是[有限自由态](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Observation/Grid.lean#L25)生成的[真实高斯混合报告](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Overlap/Input.lean#L63)，[arrayFieldLaw](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Observation/ArrayLaw.lean#L30)把报告 $y$ 读为 Gibbs 场 $g_i=\langle v_i,y\rangle$。正交性使似然中的二次项与自旋无关。
* [varianceScale](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Overlap/Scale.lean#L21) 为 $\ell^3 G_{\lfloor\ell\rfloor}$。各点 $\ell^3G_{\lfloor\ell\rfloor}\|v_i\|^2$ 有常数上界，而且在 [reportSet](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/ReportSet.lean#L26) 上有常数正下界。该集合只取格半径在 $[r_0+d,R-d]$ 内、三坐标均为偶数的点。
* 则 [bandCost](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandCost.lean#L23) 的真实平均至多为 $C_N (R/\ell)^{-N}$。它是两道格面之间的极端对数交比，控制所有两行两列的交比。由 [crossRatioBound_across_band](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/Band.lean#L105)，任意更内和更外的端点自旋表格都满足相同上界。交比不等式是四项的乘积形式，故正的独立行列重加权与各侧的非负核投影均保留。

为观测 $\phi_L+h^\gamma W$ 在 $A$ 上的记录，先除以 $h^\gamma$。对格胞 $C_i$，取 $v_i=h^{-\gamma}G_L^{-1/2}\mathbf1_{C_i\cap A}$，在它们的有限维线性张成上读报告。其余白噪声坐标独立且无信息。令 $\ell=hL$，则
$$
\ell^3 G_{\lfloor\ell\rfloor}\|v_i\|^2
 = h^{2\Delta}\frac{G_{\lfloor hL\rfloor}}{G_L}\,
 L^3 |C_i\cap A|.
\tag{3}
$$
前两因子的积趋于一。上界可取二，完全落在 $A$ 内的格胞下界可取 $1/2$。这里先固定 $h,r$ 再让 $L\to\infty$。格点下限可依 $h,r$ 才达到，最终估计中的常数却只依赖固定剂量范围及几何。变精度时把指示函数乘以强度的平方根即可。

欧氏球环情形选
$$
r_0=\lfloor 5rL/2\rfloor,\qquad R=\lfloor 4rL\rfloor,\qquad d=\lfloor rL/4\rfloor.
$$
因 $4\sqrt3<8$，整个检测立方带在 $A$ 内，且格面分别隔开两端。$k=20$ 对充分大 $L$ 可用。立方壳则选两格面严格在壳内，例如半径取 $(3a+b)rL/4,(a+3b)rL/4$ 取整，$d=\lfloor (b-a)rL/16\rfloor$，$k$ 依 $a,b$ 固定。任一固定有限组紧支端点测试最终分别只读两端格点。对任意更大自由盒常数相同。固定 $L$ 时可先将自由盒穷竭，有限组事件的各报告密度分子是有限自旋分布的有限混合，因而收敛。或者在下述取子列时同时把自由盒取得足够大。

## 连续化真实报告

只用联合弱收敛并不能直接传递后验交比。这里将报告空间统一在 $A$ 中的白噪声参考律 $\Gamma$ 上。

[正边界单臂](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Wiring/Arm.lean#L60)给 $m_j^+\le C\sqrt{G_j}$。由[同一尺度比较](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/Overlap/Scale.lean#L31)，有 $1/2<\alpha<3/4$ 使
$$
G_j/G_L\le C(L/j)^{2\alpha},\qquad 1\le j\le L .
$$
对每个槽取其最近邻距离截到一，记 $d_i$。用围绕互离点的不交小格球和给定外自旋下的单臂界，得到
$$
|S_{n,L}(x_1,\ldots,x_n)|\le C^n\prod_i d_i^{-\alpha}.
\tag{4}
$$
具体地，$d_i$ 大于足够大固定倍数的格距时，取半径为小常数乘 $Ld_i$ 的格立方体，给定其外的自旋后各球独立。每个中心自旋的条件均值绝对值由正负边界夹逼。其余槽都在这些小球外，可用 $G_L^{-1/2}\le C L^\alpha$。因此同胞碰撞也在 (4) 内。这里的 $\alpha$ 不必等于真实标度维数。

固定立方体内的二点格胞核用 (4) 及轴向归一的局部一致极限得到强 $L^2$ 收敛。对每个固定 $n$，磁窗矩收敛及[两副本重叠的强收敛](../ising-iii/vector.md#重叠读数的极限)给 $S_{n,L}\to S_n$ 在局部 $L^2$ 中成立，理由是其平方范数恰为独立两副本的重叠积分的 $n$ 次矩。也可用分离点矩收敛及 (4) 直接支配。对全 $n$ 的统一估计由[逐格积分](../ising-iii/plateau/information.md#精确阶数的磁矩平方和)给出
$$
\|S_{n,L}\|_{L^2(D_0^n)}^2\le C_{D_0}^{n}(n!)^{2\alpha/3}
\tag{5}
$$
对每个固定有界立方体 $D_0$ 成立。

记 $P_L$ 为报告密度，$N_{L,H}$ 为附加磁测试 $H$ 的未归一分子，即 $P_LE[H\mid Y_A]$。若 $H$ 是有限磁窗的多项式，由 (5) 及 $n$ 阶 Wiener 核的 $1/n!$ 等距因子，$P_L,N_{L,H}$ 都在 $L^2(\Gamma)$ 强收敛到相应的连续报告密度和分子。[后验正性传递](susceptibility.md#ising-后验的正关联)给出同样的分子论证。固定端点测试的窗只需同 $A$ 一起放在某个固定的 $D_0$ 内。

再取端点事件代数为有限磁窗的阈值事件生成的代数，测试窗可数稠密，阈值取连续极限分布的非原子点的可数稠密集。对任一这样的事件或两端交事件，$N_{L,H}$ 在 $L^1(\Gamma)$ 中收敛。确实，先用多项式在连续磁窗分布的 $L^2$ 中逼近指标，指数矩保证稠密性。格点对应指标与该多项式的差的二阶矩也收敛，因为边界为零质量，固定高阶磁矩一致有界。而分子的 $L^1$ 差至多为未条件化的测试 $L^1$ 差。对上述可数族取共同子列，使所有分子和密度几乎处处收敛。

在每个有限报告表上，非负分子表的最小非负对数交比上界是下半连续的，因为固定上界的条件为有限个闭的乘积不等式。可数表的上确界仍下半连续。具体应用时可先取有限批测试，故这些测试最终只读合格的两侧格点。在 $P>0$ 处逐表取下极限，对 $P_L q_L$ 用 Fatou，再增加有限批次。由 (3) 之前的格点定理和 $R/\ell\asymp r/h$，得到 (2)。同样的证明适用于任何紧支于开区域中的有限测试族，再以可数稠密性穷尽无界的外域。

不加报告时，[任意固定分离比的先验交比界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/Separated.lean#L98)直接给出上述先验结论。在这个步骤只需普通联合弱收敛。

## 从报告屏蔽推出空间 Markov 分隔

### 立方壳

对固定立方壳把精度 $t=h^{-2\gamma}$ 增至无穷。采用等价的耦合 $Z_t=t\Phi+B_t$，其中 $B_t$ 为测试坐标上的独立布朗噪声。当前报告是过去所有报告的充分统计量，因为过去的桥噪声独立。沿整数精度穷尽，$Z_t/t$ 逐个恢复可数磁窗；全部报告生成的额外信息只含独立噪声。由 (1)、(2) 和条件期望收敛，两侧在给定壳中全部真场后条件独立。这对任意平移、任意正宽度的立方壳都成立。后文若需添加内、外两侧的部分真实记录作条件，条件独立性保留，因为这些附加信息分别只读一侧。

### 删除远处记录

设 $F$ 是固定有限个紧支磁窗的有界 Lipschitz 函数，全部窗支于固定 $Q_M$。对任意开区 $A$、$R>4M+4$，有
$$
\big|E[F\mid\Phi|_A,\Phi|_{Q_R^c}]-E[F\mid\Phi|_A]\big|
\le C_F R^{-\Delta}\qquad\text{几乎处处}.
\tag{6}
$$
关键是它对 $A$ 一致，甚至 $A$ 可以伸至无穷远。先取有界 $A$ 上任意固定精度的高斯报告替代 $\Phi|_A$。格点给定这些报告以后，后验只有任意实外场。再给定 $Q_R$ 外全部格点自旋，内部条件律在正负边界之间。用共同的单调耦合夹住任意两种界值。由 [Ding、Song、Sun 定理 1.1](https://arxiv.org/abs/2107.09243) 和正边界单臂估计，内窗每点在两个极端耦合下的归一自旋期望差至多
$$
C\sqrt{G_{\lfloor RL/2\rfloor}/G_L}.
$$
可把外记录取为保留试验所需的任意有限组、支于 $Q_R^c$ 外侧的窗。乘测试绝对值并对格胞积分，Lipschitz 性给定同一报告时 $F$ 的预测差上界 $C_F$ 乘上述根号比。对固定 $R$ 取连续极限，根号比趋于 $(R/2)^{-\Delta}$。

传递最后这个条件估计时，写成对任意非负外部事件指标 $H$ 的不等式
$$
|E[FH\mid Y_A]-E[F\mid Y_A] E[H\mid Y_A]|
 \le C_F R^{-\Delta} E[H\mid Y_A].
$$
由上一节的分子收敛，对每个有限窗事件成立，再由单调类得到全部真实外记录。按立方壳的耦合让精度增至无穷，最后使 $A$ 在有界区中穷尽，即得 (6)。该论证没有把两个递减或递增的无限条件代数形式交换。

### 平板和球环

固定开平板 $A=\{0<x_3<w\}$。取半边长 $2R$、顶面在 $x_3=0$ 的内立方体，等中心向外扩大 $w$ 得外立方体。这个立方壳在 $Q_R$ 中恰好是 $A$ 在 $Q_R$ 中的部分。由立方壳分隔并补入 $A$ 与 $Q_R^c$ 上其余真实记录，固定在两侧的紧支磁柱函数在给定 $\Phi|_A,\Phi|_{Q_R^c}$ 后条件独立。$R\to\infty$ 用 (6) 于这两个函数及其乘积，得到平板分隔。柱函数稠密性扩到全部半空间记录。

再取两个球之间的环带。先选环带内一张同心球面，在它的切点作反演，将这张球面变成平面。选一张与该平面平行且足够近的平面，其反演回去是与前球面内切的另一球面，除切点外两面之间的开域全部落在原环带中。平板分隔和磁场共形性给出这个开域的分隔，原内球及原外部各在其一侧。补入原环带内剩下的两侧真记录，即得所求的分隔。球面、平面及孤立点可从测试中切去，因为二点核局部可积，光滑切除趋于原测试的均方极限。

## 得分的直接应用

固定单位观测 $h=1$。支于单位球的光滑半密度速度的增广得分 $U$ 见[局部正噪声估计](../ising-iii/plateau/fisher.md)。由刚证明的 Markov 性，可用 $B_4$ 中的磁记录及噪声读出 $U$。取 $R=8r$ 足够大，先给 $Y_A$，再给 $B_r$ 的全部报告。后一次更新只涉及 $I$ 中的真实状态，所以 (1) 的交比结论保留。对一般可能没有条件密度的报告，可先取有限坐标，每个有限高斯似然为正的单侧重加权，再穷尽坐标使用条件期望收敛。于是给定 $Y_{B_R}$ 后，任一中心化的 $I$ 可测变量与 $O$ 可测变量的条件相关系数至多
$$
\rho=\min(1,e^{q(Y_A)}-1).
$$
在给定 $Y_{B_R}$ 后，$U$ 用 $I$ 的真实状态即可读。于是
$$
\|E[U\mid Y_{B_R},\Phi|_{B_R^c}]-E[U\mid Y_{B_R}]\|_2^2
\le E[\rho^2 U^2]\le C_N R^{-N} E U^2.
\tag{7}
$$
最后一步利用 $\rho^2\le C q$，$\rho$ 与 $U$ 的读取区域相距固定比例以上，故可先积独立噪声再用先验分离。任意更大的报告域的预测差也满足该上界。特别地，任意幂的[裁剪估计 (11)](../ising-iii/plateau/raw.md#局部一阶得分的裁剪)由此获得，不必另取高于二的得分矩。

在[局部得分](../ising-iii/plateau/fisher.md)、[同步运动](motion.md)及[径向低谱展开](../ising-iii/plateau/criterion.md)的其余前提下，(7) 接[一转动三平移论证](../ising-iii/plateau/raw.md#一转动与三平移)即可得到磁对的非零三阶自旋二投影。这里用的是连续有噪报告和物理尺度收缩的磁对，不据此声称固定单圈的格点定标已经获得。

## 哪些步骤可移植

格点报告向量的归一、正交似然、核强收敛、可数事件交比传递和从立方壳到真实 Markov 的精度极限均不要求二值性。将 (6) 作为弱的远端稳定假设时，平板和球环步骤也只用共形几何及条件独立。真正的二值输入包括格点的均匀正边界单臂上界、任意实外场的边界影响比较，以及 [Ising II 的单带幂估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandDecay.lean)。对 XY 后验并未证明这一组输入。若直接证明欧氏球壳 (2)，则给定完整真圆环时的 Markov 性可以在每个有足够宽度的圆环上由同一精度极限得到。
