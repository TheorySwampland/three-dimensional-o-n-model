# 下降纪录和触面迹的占量

下文均为研究推导，待复核。模型是三维最近邻零场铁磁 XY 在自由磁化率阈值 $\beta_\chi$ 的全格自由态。W 表示方差定标的磁场每个标度子列极限的四点均满足 Wick 分解。取 $G(x)=\langle s_x\cdot s_0\rangle$，$X_R=\sum_{|x|_\infty\le R}G(x)$，$A_R=X_R/R^3$，$D_R=A_RX_R$。$F$ 是[单份镜面折叠](../../sector/fold.md)中触面迹的原始访问集，$K_0$ 是正半空间内固定紧长方体。正容量 $C_+$ 为以全格 $G$ 计算的概率最小能量的倒数。关于 $F$ 的期望先取对称自由盒上极限。

## 容量修正

* 只用 W，[全半径估计 (0)、(5)](cost.md)给 $\mathbb E C_+(F\cap RK_0)=o(X_R/\log R)$。若 $D_R$ 最终超过每个固定的对数幂，则对每个固定 $M>0$ 有 $\mathbb E C_+(F\cap RK_0)=o(X_R(\log R)^{-M})$。
* 在 W 下，若 $D_R$ 沿某列至多为一个固定对数幂，[转折列估计 (2)](cost.md)在满足[固定正源障碍](../../large-charge/positiveobstacle.md)的同一列上给 $A_R\,\mathbb E C_+(F\cap RK_0)\lesssim 1/\log R$。这从[原有孔集结论](../hole/README.md)去掉了普通二点和的上指数限制。该分支已得到正源障碍中的 (14)，还缺 (15) 的延拓。
* 在 W 下，若 $\liminf_R\log X_R/\log R\le 3/2$，或更一般地满足[旧下降纪录的数量条件 (1)](core.md)，可在不限制 $D_R$ 对数幂的情形下选出转折列，并在每个样本上删去期望个数为 $o(X_R)$ 的余点。留下的点集归一化平均容量趋零。这个结论不要求此前的平方泡图在各个尺度之间分散。

以上对应 Ising I 的[命盒矛盾](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/IsingI/BoxHit/Contradiction.lean)中[能量修正](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/support/NonGaussianQFT/Energy/Correction.lean)所需的代价项。第一条按 $X_R$ 归一后还需乘以 $D_R$，第三条删掉的少量点仍可能承担大部分容量。尚未在 W 下对超对数幂分支的整个触面集证明小代价修正。

## 方法

1. [跨越纪录缺口](jump.md)给两个相邻普通纪录之间的锥中传递量以局部荷二权的固定负幂下界。普通二点如果骤降，提前停止近端移动，给独立普通开迹的重叠留下普通二点比值。
2. [剩余权](weight.md)在足够宽的每个指标段上，去掉任意 $m-1$ 个固定宽度的峰值邻域后仍保留定量的下降纪录总权。段的倍率只需与 $m$ 成正比。关键是荷二权高而普通二点振幅不高时，可以在该处重新起算传递量。
3. [真实根低尾](trial.md)用同一迹上多层固定高矩和单层任意高矩分别控制大层和负因子。对固定大 $m$，可选间距 $d(m)$，使真实根迹在 $m$ 个分离下降纪录上达标不足固定比例的概率至多 $e^{-cm^\gamma}$。允许最外探针到根高度的固定小比例。最小间距没有随 $m$ 的统一控制。该页 (8) 允许给相邻二进指标分配任意没有大单项的确定性概率权。
4. [逐段计费](cost.md)使用保留小盒旧读数的条件版本。这一版本仍需前后探针半径之间有幂次分离，单凭上面的固定相对倍率估计不能反复条件化。[大份额子集](core.md)则采用不带旧读数的版本。

另有一个[同一缺口附近的二荷与三荷比较](density.md)。在 W 且普通二点和上指数严格大于 $3/2$ 的分支，[此前的大信号密度](../../embedding/association/peak.md)与[三荷必要条件](../../embedding/association/third-peak.md)可同时定位到一批短指标区间，三荷的损失可按局部荷二峰值的固定幂计算。
