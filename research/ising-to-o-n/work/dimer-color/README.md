# 双匹配、平面磁荷与净流

[研究问题](../../ENTRY.md) · [匹配表示](../sector/matching.md) · [单流的全尺度下界](../ward/peak.md)

## 从非高斯问题出发

令 $z_x=s_x^1+i s_x^2$。对非负磁窗 $f,g$ 写 $U=\langle z_f\bar z_g\rangle>0$、$\rho=U/(\|z_f\|_2\|z_g\|_2)$。本目录主要估计
$$
 D_n=\frac{\langle z_f^n\bar z_g^n\rangle}{n!U^n},\qquad d=1-D_2 .
$$
高斯场在这个测试下要求所有固定 $n$ 的 $D_n=1$。以下为研究推导，尚待复核。

| 问题 | 已得到的比较 | 范围及限制 |
|---|---|---|
| 两个不交区域的电荷传输 | [圆周整体角](shape.md)给 $dT_{A,B}\ge\rho/(4e^2)$，[球面条件角](sphere.md)给 $dT_{A,B}\ge c\rho/(1+\log(1/\rho))$ | 依次适用 XY 与 Heisenberg，$T_{A,B}$ 是两个区域分别钉住的相对角曲率。四分量另有谐波收缩。 |
| 体积净流压强下界 | [多项式截断](truncation.md)和[任意分量的延伸](vector.md)给某个固定实参数的 $P_R(T)\ge c\min(R,1/d)-C$ | 前两种模型直接有此定量式。任意 $N\ge2$ 在 $n\le\delta R,D_n\ge e^{-n}$ 时有 $P_R(T)>n$。取两个分离窗，$\rho$ 有正下界。 |
| 平滑体积净流的指数矩上界 | [圆周开迹与接线](wire.md)、[三分量接线](heisenberg.md)给 $P_R(T)\le C_T(1+\sum_{2^j\le R}\mathcal A_{2^j})$ | $\mathcal A_s$ 为固定环带曲率，XY 可换标准柱体。另见[随参数移动的分块](diagram/cube.md)。 |
| 小参数与方差 | [触面迹的位移](diagram/displacement.md)给 $\operatorname{Var} I(u)\le C X_R/R$。[体积窗](diagram/flux.md)、[截面与增量](diagram/slice.md)给含尺度因子的线性指数矩 | XY，$X_R$ 是半径 $R$ 的二点和。这些小参数估计不覆盖压强下界所需的固定大参数。 |
| 两窗尺度悬殊 | [最短路与多层角收缩](diagram/distance.md)给内窗半径 $s\le R^\gamma$、远窗距原点至少 $R$ 时 $d\ge c_\gamma s^{-1}e^{-C\sqrt{\log s}}$ | 临界 XY，$\gamma<1$ 固定。另有固定图及两窗的零点尾部精确常数，起始序号未统一。 |

在三维临界 XY 自由态，使用[零动量刚度研究稿](../continuity/onset.md)的 $\mathcal T_R=o(R)$，两固定形状的分离窗在[纪录尺度](../infrared/scale.md#纪录尺度与反射块)上有 $R d\to\infty$。仍需严格强于此的估计才能排除高斯极限。若能证明上述一个光滑厚面窗在所需固定参数的无源流压强一致有界，则同一列的四点缺口有正下界。几何及参数的量词见[压强下界](truncation.md)。这里没有证明压强或曲率的一致有界性。

## 路径与零点

* [无重复谱抽样](spectrum.md)把任意条不交路删去后的全部配分系数一阶和二阶矩，化为删除同数谱项的抽样。它也给出同侧开路数的分布。[保留部分贯穿路](charge.md)得到柱上二阶相对熵的指数率。
* [有向路径读数](net.md)给出全部实频率上的双路正弦乘积恒等式，误差至多 $d$。[磁流压强](pressure.md)给出总流的逐次合并和一阶响应的定量界。[实指数商](sixth.md)利用荷数趋于无穷消去上界常数。[镜像选择](image.md)给出多磁腿、单流插入的 Walsh 选择规则及高斯候选下的触面二项律。
* [稳定端角的三阶公式](stable.md)对任意齐次实稳定多项式给出非负留数与方差、三阶中心矩分解，并对任意两个方向证明 $|G'''[u,v,v]|\le\operatorname{osc}(u)G''[v,v]$，其中 $G(h)=\log p(e^h)$。[零点单性](diagram/zero.md)和[桥边比较](diagram/bridge.md)研究圆周模型的首根及运动。
* [单行揭示](reveal.md)、[沿路后验](posterior.md)、[不同列权](entropy.md)与[共同记录](record.md)控制沿路径揭示时的端点误差。[双前缀](grid.md)给出整条路径互信息的差分公式，尚未将端点估计推广至两条完整轨迹。
* [高编号克隆](clone.md)与[附加点](leaf.md)给出原自旋和双副本重叠的匹配读出。[温度方向](temperature.md)比较带符号边能量与跨副本读数。[整缝高阶矩](diagram/seam.md)在指定电荷窗口去掉线性切缝估计的对数损失。

## 固定图的限制

[有向总图](obstruction.md)、[逐定向比较](directed.md)、[双标记](cross.md)及[四端递归](diagram/identity.md)分别给出若干过强比较的障碍。[带标记的局部图](diagram/mark.md)、[有限核心](diagram/core.md)和[四面体](diagram/tetrahedron.md)则保留了一批可验证的单泡不等式。固定图上的反例不否定 Gibbs 权重求和后的临界不等式。
