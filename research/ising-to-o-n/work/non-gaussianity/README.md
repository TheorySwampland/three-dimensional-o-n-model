# 从 Ising I 到球面自旋的非高斯性

[研究问题](../../ENTRY.md) · [全局进展](../../output/status.md) · [Ising I 原证明入口](../../input/README.md) · [此前的迁移分析](../ising-i/transfer.md)

这里的结论是研究推导，待复核。临界非高斯性仍未无条件证明。没有另行编译 Lean。

## 一条普通开迹

取零场铁磁 XY，$z_x=e^{\mathrm i\theta_x}$，$G_{xy}=\langle z_x\bar z_y\rangle$ 为点积核。固定同一非负窗 $f$，$V=G_{ff}$，$m_x=G_{xf}$。四阶量取
$$
 D=V^2-\tfrac12\langle |z_f|^4\rangle=-\tfrac43\kappa_4(\Re z_f).
$$
在[单窗四阶判别](../os/gaussian.md)下，一个固定宏观正窗的 $D/V^2$ 有严格正上极限就足以给出非高斯重构子列。

1. Ising I 的[有限图证明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/FourPoint/Finite.lean#L201)分开使用[搭档选择](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Hit.lean#L165)和[命中代价](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Current/Cost.lean#L178)。第一步在四臂处换回一对源且不改已查边，第二步把单流分量与独立双流分量的命中交给接通质量。对 XY，[双副本开迹](../ising-i/trace.md)已给一访和二访，但[同图重配](../switch/identity.md)读出的是端点分割分歧。单个配对的[完整相交](../loop/obstruction.md)也不能统一计费。
2. [停时标记](competition/stop.md)在普通有源流的开迹上读取剩余二点响应。给定标记位置 $x$，在响应首次降到阈值时改换终点，取代逐样本选择搭档。[极小权与势比较](competition/bubble.md)在较早停时保留仍未停的点，给出任意有限图的同窗单泡下界，代价为[混合命中](../ising-i/mixed.md)的质量 $H$。没有假设两条共享物理流的分支独立。另有[正容量](competition/capacity.md)和[两个独立终态同时损失](competition/independent.md)。共同损失点不一定在开迹上。
3. [沿时间积分](intersection/response.md)把下降的一部分直接交给 $D$。对局部余项只需估计 $H_{ij}(y)=\langle z_i z_j\bar z_y^2\rangle$。这里 $H_{ij}(y)$ 有端点下标，与混合命中 $H$ 不同。结合[单点附近的一访估计](../large-charge/nearleg.md)与[荷比](../large-charge/chargeratio.md)，得到[同窗下界](intersection/record.md)及[三处分离磁窗](intersection/separate.md)的版本。

## 临界尺度

在三维最近邻 XY 的自由磁化率阈值 $\beta_\chi$，先固定几何再取自由穷竭。令 $R=2^n$，$X_R=\sum_{|x|_\infty\le R}G_{0x}$，$w_i=2^{3i}\langle z_0^2\bar z_{2^i e_1}^2\rangle$，$V_n^2=\max_{i\le n}2^{-2\eta(n-i)}w_i$，$d_s$ 是半径 $s$ 的等权窗的 $D/V^2$。若 $0<\eta<\sigma<1/2$ 且在该半径
$$
 X_s\le C_0(s/R)^{3/2+\sigma}X_R\quad(1\le s\le R),
$$
则
$$
 d_R\gtrsim (1+V_n^2)^{-(3/2-\sigma)/(\sigma-\eta)},\qquad
 d_{128R}\gtrsim (1+\sqrt{w_n}V_n)^{-(3/2-\sigma)/(\sigma-\eta)} .
$$
这些下界没有使用荷二总和也在该处创正增长纪录的条件。若所有极限都为高斯，则沿每一列这样的半径 $w_nV_n^2\to\infty$。尚须排除这一发散，也尚未证明普通增长指数一定严格大于 $3/2$。可与[同步增长区间](../large-charge/shellinterval.md)、[荷二增长判据](../large-charge/chargecriterion.md)和[三荷边界](../embedding/association/third-boundary.md)对读。

## 温度无关的球面估计

[相对三腿下界](bubble/probe.md)对整数 $N\ge2$、任意非负窗与两个探针给出逐项四点下界及普通单访的严格损失。这里先取单分量核，转到路径时换点积核。[首达与末访](bubble/return.md)把正源方差延拓问题分解成同一份中段有源流上的重数涨落、重访代价和未出界余项。[三、四分量的稀疏删除](bubble/sparse.md)允许删去任意多的低相互作用点。要接[正源障碍](../large-charge/positiveobstacle.md)，仍缺临界大盒整面或相应随机集合上的延拓。

## 与长柱电荷的关系

[早期的长柱研究稿](https://github.com/TheorySwampland/three-dimensional-o-n-model/blob/135e055b3af1fff3c887546d3639279aacabfbcf/research/ising-to-o-n/work/large-charge/proof.md)用[折返概率](../large-charge/return.md)表示 $E_{q+1}+E_{q-1}-2E_q$。两份同荷流在差方向重新配对，条件于左腿全部贯穿后才能用反向的两种相邻荷取样。选择停点时，未披露的配对仍须保留条件均匀性。有限图的终点比较与该公式都利用了可在探索途中改变后续的概率律。前者使用普通链的连续时间与剩余耦合，后者在指定净荷的两份流上使用方向反转。两种停止的代价不同。由[更新的电荷检验](../continuity/charge-slow.md)到场论仍缺能量增益，本文的局部损失未证明该项。
