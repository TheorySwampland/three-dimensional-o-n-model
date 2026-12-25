# 单轴条件 Ising 磁平方在整批删圈的任意子集上同时可加

**研究推导，待复核。** 对[磁极点](../arrival/polemode.md)和[原真空新增边数](ewens.md)，先抽整份未染色的真空圈表，再独立给每枚圈一根实轴颜色。若一批圈被独立挑出，且各入选概率的平方和紧，则挑出以后可任意选择其中的子集添到某一根实轴上。该轴的条件 Ising 磁方差增量在所有子集上一致等于两倍所添圈的定标实际时间，误差趋零。这允许看过全部颜色和步列以后才选子集。

## 设定和结论

三维最近邻铁磁单位球面，固定有限 $N\ge3$，偶周期磁化率端点 $\beta_*$、W 和可积二荷牛顿纪录，沿用[磁极点](../arrival/puncture.md#两份多项式)的 $J',F,H$ 及极限次序。写 $\tau=1-\delta,\ d_0=\delta/\tau$，各圈的时间、长度和新增边记为
$$
       T^\gamma,\qquad x_\gamma=H\cdot T^\gamma/2,\qquad
       y_\gamma=d_0 n_\gamma .
$$
包括零步圈，它们的 $n_\gamma$ 为零。取每枚圈的独立均匀颜色 $\xi_\gamma\in\{1,\ldots,N\}$。另在给定未染色的圈表以后，独立以概率 $p_\gamma$ 将 $\gamma$ 放入表 $D$，与颜色选择条件独立。$p_\gamma$ 可依整份未染色的表，假设
$$
                            \sum_\gamma p_\gamma^2
                  \quad\text{在所取极限中紧}.                     \tag{1}
$$
例如在[全轴实际删除](../arrival/law.md#参数及结论)中，取任意固定时刻以前的全部删圈，$p_\gamma=1-e^{-s x_\gamma}$，由[原圈平方长度 (6)](../arrival/law.md#未删以前的圈)即有 (1)。

给每个轴 $l$ 取未选中的平方振幅，以及它在未选圈上的新增边总量，
$$
       A_i^l=\sum_{\gamma\notin D:\ \xi_\gamma=l} T_i^\gamma,
            \qquad Y_l=\sum_{\gamma\notin D:\ \xi_\gamma=l} y_\gamma.
$$
对一张单轴平方振幅 $A$，取零场 Ising 符号 $\sigma_i$，耦合是 $J'_{ij}\sqrt{A_i A_j}$，定义
$$
          U_k(A)=\mathbb E_A^{\rm Ising}
                            \left(\sum_i F_i\sqrt{A_i}\sigma_i\right)^{2k}.
$$
$U_1$ 是单轴条件磁方差。对任意固定正整数 $k$，有
$$
 \boxed{\quad
       \max_{1\le l\le N}\ \sup_{S\subseteq D}
        \left|U_k\!\left(A^l+\sum_{\gamma\in S}T^\gamma\right)
                  -\left(2Y_l+2\sum_{\gamma\in S}x_\gamma\right)^k\right|
                           \ \longrightarrow0
                                  \quad\text{依概率}.
            \quad}                                                  \tag{2}
$$
其中 $x_\gamma$ 也可以同时换成 $y_\gamma$。特别地，对 $k=1$ 用 $S=\varnothing$ 的式子相减，就得到任意子集上的增量。可将子集分别分给不同颜色，也允许丢弃一部分。这种取法不要求改色后仍保持原来的 Gibbs 律。对于无限的零步圈，正时间和几乎处处收敛，各子集的上确界可按有限子集取逼近。

## 原颜色上的磁边数

先不挑选圈。写 $\widetilde A^l=\sum_{\xi_\gamma=l}T^\gamma,\ \widetilde n_l=\sum_{\xi_\gamma=l} n_\gamma$。按[实轴分色](../traceaxis/color.md#一份公共的底层测度)，全部 $\widetilde A^l$ 的联合律就是实际自旋逐轴平方的联合律。给定这些平方，方向的条件符号是独立的各色 Ising。并且
$$
     \mathbb E[u^{\widetilde n_l}\mid(\widetilde A^b)_b]
       =\mathbb E_{\widetilde A^l}^{\rm Ising}
                   \exp\left(\frac{u-1}{2 d_0}
                           \left(\sum_i F_i
                              \sqrt{\widetilde A_i^l}\sigma_i\right)^2
                        \right).
                                                                    \tag{3}
$$
确实给定各色平方以后，每色真空取强度 $1/2$。给第 $l$ 色的新增边计数，等于将其秩一耦合乘 $u$，相应的方向配分比就是右侧。因而对这根轴的联合律，可以先抽符号，再按右侧给出的强度取一个 Poisson 数。

由[极点条件符号 (3)](../arrival/polemode.md#条件符号的后果)，给定逐轴平方时真实单轴磁平方的平均条件方差趋零。简言之，任意两轴的磁平方差由这份资料在二阶均方恢复，而两轴的条件方差相加即为差的条件方差。再由所有固定磁矩有界，磁平方与其条件均值之差在任意固定阶范数趋零。再计入 (3) 中的 Poisson 化误差，或直接用条件方差和高矩，给出
$$
                  U_k(\widetilde A^l)
                            -(2d_0\widetilde n_l)^k\to0
                          \quad\text{于每个固定有限阶范数}.         \tag{4}
$$
具体地，Poisson 数乘 $2d_0$ 与其条件均值之差的均方为 $2d_0$ 乘该均值的期望，趋零。各阶矩上界由 Poisson 下降阶乘矩直接得到。此处只论指定轴的平方表和该色的新增边数，不需将整张未染色图和真实符号作联合取样。

## 任意重指定短圈的两个端值

给定未染色的表，固定 $\epsilon>0$，将 $y_\gamma\ge\epsilon$ 的圈称为长圈，其余称为短圈。这一界按新增边数划分。长圈数至多为 $X/\epsilon$，其中 $X=\sum_\gamma y_\gamma$ 有各阶矩界，见[新增边总数 (4)](ewens.md#按总数分组)。

对于短圈，规定一根固定颜色 $b$，把所有入选的短圈一并改为该色，其余短圈颜色不动。只读最终颜色时，短圈仍条件独立，每枚的颜色律为
$$
                   (1-p_\gamma)\operatorname{Unif}\{1,\ldots,N\}
                                  +p_\gamma\delta_b .
$$
相对原独立颜色的密度二阶矩是
$$
         \prod_{\text{短圈}}\big(1+(N-1)p_\gamma^2\big)
                 \le\exp\!\left((N-1)\sum_\gamma p_\gamma^2\right).
$$
对于可数表，先在有限子表上用此式，平方和有界时用密度鞅的二阶有界性取极限。另指定长圈的任意颜色表，每份指定的密度二阶矩至多再乘 $N^{\#\text{长圈}}$。故 (4) 的依概率收敛对以下全部取法同时成立，先对短圈作上述一份固定改色，再对长圈任意改色。确实，先将两份紧量 $\sum p_\gamma^2$ 及长圈数截在固定常数，按未染色表的可测顺序给长圈编号，在有限多种颜色表上用 Cauchy 和并界，再放开截断。允许原入选资料在决定长圈颜色时使用，因为有限并界已覆盖全部指定。

对任何轴 $l$，按 $b=l$ 及任取 $b\ne l$ 作两种端值。保持长圈的同一份颜色选择，这分别使入选短圈全部进入 $l$ 或全部不进入。对中间任意子集，$U_k$ 被这两种端值夹住。确实零场铁磁 Ising 的 Griffiths 不等式给所有非负窗磁偶矩随外腿及每条耦合不减；单轴平方振幅增加时这两种参数都不减。长圈的颜色可只在入选者中调整，将指定的子集分给 $l$，未入选的保持原样。

## 去掉短圈和长度误差

短圈的入选 $y$ 总量依概率可忽略。给定未染色表，其条件均值至多
$$
      \left(\sum_\gamma p_\gamma^2\right)^{1/2}
                         \left(\epsilon X\right)^{1/2}.
$$
用 (1) 和 $X$ 的紧性，先按固定 $\epsilon$ 取极限，再送 $\epsilon\downarrow0$ 即可。故上述两个端值的 (4) 右边之差最多为 $C_k(1+X)^{k-1}$ 乘这份入选总量，最终依概率趋零。这给出 (2) 中使用 $y$ 的版本。

最后
$$
   \mathbb E\!\left[\sum_{\gamma\in D}|x_\gamma-y_\gamma|
                                 \,\middle|\,\text{未染色表}\right]
       \le\left(\sum_\gamma p_\gamma^2\right)^{1/2}
                         \left(\sum_\gamma(x_\gamma-y_\gamma)^2\right)^{1/2}.
$$
由[同圈平方差 (1)](ewens.md#每张有限图上的公式)及初始磁极点的高斯矩，第二因子趋零，第一因子紧，故左侧及对应随机总量都依概率趋零。代入前一结论即得 (2)。

上述证明还允许在单轴上任意逐位置挑选一份中间的短圈振幅。即保持所选长圈的整个时间表不变，入选短圈在每个点的增加量可以是零和它们在该点的全部时间之间的任何值。此时右侧只计所选长圈，误差按先取极限再送 $\epsilon\downarrow0$ 的次序依概率趋零。这由同样两个端值直接夹住，不适用于只添一枚长圈的任意空间片段。
