# 删图时的首根与高斯极限

研究推导，待复核。目标是传递原格距上的四阶 Wick 性，供删图估计使用。一般单边增强的首根符号仍开，已有[等价表述](../../non-gaussianity/zeroedge/equivalence.md)、[端点补偿](../../non-gaussianity/zeroedge/angle.md)和[并联比较](../../non-gaussianity/zeroedge/terminal.md)。

| 编号 | 结论 | 依赖 | 范围 |
| --- | --- | --- | --- |
| Z1 | [删边总量与首根](cost.md)给 $V-V'+(\lambda')^{-2}\le \sqrt{d(2B+1)/3}$，并可按同窗实场损失检验 | [零点乘积](../../dimer-color/diagram/zero.md)、Ginibre。熵加强另用[正场响应](../../lee/response.md)及[荷四点](../../sector/matching.md) | 非负窗，$d$ 是原图负四阶累积量，$B$ 不超过删去总边强 |
| Z2 | [原图一次热响应](tangent.md)给弱图极限的高斯因子方差下界 $C(C+D)^{-1}C$，从而同时限制所有有限零点 | Z1 的熵估计、[中心化能量指数矩](../../lee/energy.md#指数矩)、零点乘积 | 原图所测磁窗联合高斯，削弱矩阵 $R$ 满足 $\operatorname{tr}(RGRG)=O(1)$ |
| Z3 | [有孔图的总边量](sparse.md)控制实场压力、所有固定阶磁矩及首根。任意 $O(R^{1+\eta})$ 条边完整删除只损失严格负幂，合格半径按 $b_R$ 计每条边 | Z1、[能量与同号荷](../../lee/energy.md)、[两臂](../drift/cone.md)、[纪录传递](../winding/record.md) | $\beta_\chi$ 以下的任意最近邻子图，窗系数为 $O((R^3X_R)^{-1/2})$ |
| Z4 | [位置权与辅助偶极](envelope.md)、[全部半周偶读数的真指数矩](dose.md)给任意有孔图 $\|\sum h_x(F_x-E F_x)\|_p\le C_r p\sqrt{Y_R}\|h\|_2$ | [分离多点](../../non-gaussianity/twoplane/envelope.md)、[纯二荷交换](../../non-gaussianity/radiallaw/charge.md)、[半周偶支配](../channel/double.md) | 无增长历史或标准柱假设。只要固定半径的局部读数 |
| Z5 | [磁窗的双向扰动](dose.md#磁窗的双向扰动)保留全部磁窗极限及非负窗首根，允许局部超过临界强度 | Z3、Z4 | $R^{3/2}B_\rho(R)/\sqrt{Y_R}\to0$，近邻变动的二范数至多 $c_*/\sqrt{Y_R}$ |
| Z6 | [有限标记的活动时间](active.md)在白噪声列归零，得到[全部固定剂量的指数矩与双向改强](white.md)，不限制原磁窗极限为高斯 | Z3–Z5、[实色标记](../winding/mass.md)、[二荷白噪声](../winding/white.md) | $u_R\to0$，近邻变动逐边至多 $A/\sqrt{R^3Y_R}$，$A$ 任意固定 |
| Z7 | [热余量识别](residual.md)。原磁场高斯时，若给定磁窗后的热读数方差恒定，则扣除二次投影的余量与磁场独立，热倾斜保持联合高斯 | Z2 的实场比较思路、零点乘积 | 一侧小热倾斜满足磁场 Lee–Yang 乘积，热读数有小指数矩 |
| Z8 | [局部能量差的支配](overlap.md)与[两重叠恢复平方](square.md)，可在同一权里分别改变正、负模式的质量 | [实色奇偶表](../channel/double.md)，高斯配对；另见[小胞正质量](../virial/mass.md) | 支配用于固定格步的实色词；恢复要求协方差局部平方可积及原点平方平均发散 |
| Z9 | [差场压低](sync.md)及[共同模式放大](amplify.md)。同点二荷的二阶条件矩可传给近邻热扰动，只对一根实轴条件化即可 | Z4、Z7、Z8 | 磁高斯列，分片二点强局部平方收敛，二荷满足所列条件矩。一般情况未得最后一条 |
| Z10 | [固定振幅的符号比较](sign.md)给任意删图的熵判据。在真实有孔图上，若 $M=\sqrt{Y_R}\|\Delta\|_2$，则原方差单位下弱图四阶亏损至多 $C(z e^{C M^2})^{1/(1+CM)}$，$z$ 为原相对亏损 | [实色正性](../thermal.md#两份样本中的支配)的有限图展开，定量估计再用 Z4 | 允许完整删除点、边；不要求 $u_R\to0$，也无需方差两端接近 |
| Z11 | [两轴分别改强](axis.md)把原磁场联合高斯传至近邻两轴和同点易轴的任意带号小扰动 | Z4、Z10、[球面零点锥](../../continuity/cone-source.md#实铁磁图) | 两根轴固定，三个表的二范数总和至多 $c_*/\sqrt{Y_R}$，改动的原边有固定正下界 |
