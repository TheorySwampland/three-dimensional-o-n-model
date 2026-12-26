# 纯荷标记与双层脉冲

三维临界自由 XY 的原格探索推导，均待复核。W 指[非零全格距磁极限](../normalization.md)。取齐次场 $m=M(h)\asymp a_s,\ m\le\epsilon_0a_s$，$U=\langle z_0^2\rangle_h\asymp b_s,\ q=hms^3$。目标是在正场斜率有正下界时排除 $q\to0$。

* P1 [纯荷匹配](matching.md)把同号一荷、二荷的任意剂量化为单顶点权及匹配边权。和层与差层的端色改动给每条交替圈一个二阶矩阵乘积的迹。依赖[交点的补配](../conductance/contact.md)及[交替圈](../antibubble/cycle.md)。任意有限铁磁图。
* P2 [纵向中心化](center.md)将[横向增压](../antibubble/exponential.md)的平方和界推广至两份中心化自旋的任意双线性耦合，使用[折叠正性](../arm/axis.md)。P1 给出单迹权 $1+u(D-2)$ 的补偿压强。平方和小量条件下结论成立，包含 W 且 $q\to0$ 的情形。
* P3 [真实交点的两条交替弧](arc.md)在 W 且 $q\to0$ 时都趋于长弧，允许另一层采用重数给定后的任意独立完全匹配。依赖[同盒平方和](../conductance/block.md)和[各分支时间下尾](../conductance/branch.md)。结合 P1 得未改权图上的端色系数极限。
* P4 [铁磁竖边的同点二荷](vertical.md)在 W 且 $q\to0$ 时横向解耦，允许 $w\chi$ 在 $[0,1)$ 的任意紧区间。依赖[单层两腿](../arm/pairing.md)、[三点远端](../../large-charge/onefar.md)、[逐段撤竖边](../../dimer-hit/bulk.md)及[二荷普通腿的平方和](../conductance/excess.md)。其中两根指定横腿的平方小量还对单层任意振幅削弱成立。

## 横向二荷的行和

在 W、$q\le1$ 和上述磁化半径条件下，下列各项不需要柱曲率或共形。只对正场取周期盒极限。

* P5 [单弱端的标记交换](exchange.md)在任意余振幅下只转移一枚普通端，保留全场终点。自辅助腿留下真实终点附近时间。用[停时交换](../amplitude/damage.md)、[普通匹配](../amplitude/match.md)与[远三点](../../large-charge/onefar.md)。
* P6 [全场实色路总时间](path.md)由 P5、[总时间分数阶矩及二点损失](../conductance/duration.md)、[换端不等式](../amplitude/face.md)得任意固定阶矩。时间单位 $U/(hm)$，不同于折叠开迹的 $m/h$。
* P7 [两弱端的标记交换](pair.md)用 P5 的位置表估计和[两端转移](../../non-gaussianity/fourarm/pair.md)，保留同一真二荷、两条带标记场路及相邻普通终点三种余项。
* P8 [任意余图上的实桥时间](sparse.md)用 P5、P7 和[横向核极大值](../antibubble/maximum.md)。高磁点上的单端稀疏时间可取幂 $\alpha\in(2\Delta/3,1-D_2/3)$；低磁点的两端交换只需余项的小幂。
* P9 [两种停时的损失](damage.md)用[同根触面](../../continuity/real-wick.md#反射图和二阶球谐)、[点积差与同号荷](../../lee/energy.md)及[二点损失](../conductance/duration.md)，在根圈上暂留待证行和的平方根。
* P10 [横向二荷行和](bound.md)由 P6、P8、P9 得普通实桥的二阶总时间。再用于根圈的相邻终点项，吸收 P9 留下的小幂，得 $\Theta_h\lesssim1$。沿 $q\to0$ 场列的每个固定倍率场可重选半径使用。

P3 本身未将重复配偶的时间下界传给真实接合。P4 的局部解耦不控制单层行和。P10 给出的常数上界已足以进入[同层与跨层之差的响应检验](../surplus/response.md)，不要求先证明 $\Theta_h\to4$。

## 全格内区的非齐次场

取 $R\ge1000s$，$J=R/s$，$H_s=1/(s^3a_s)$。假定在全正边界有 $W_R\lesssim a_s$，在 $Q_{10R}$ 内所施加的非负纵场 $h\lesssim H_s$，外部任意。这里 $s$ 可以远小于 $R$。以下结果均待复核。

* P11 [内区局部输入](local.md)由[齐次场上界](../surplus/selection.md)、[各层估计](../amplitude/planar.md)及[内区归纳](../amplitude/interior.md)给出所有固定阶标签表和局部时间矩。普通核及磁矩的距离上截到 $s$，可对有限子图用全格上盖。
* P12 [二荷倾斜](tilt.md)给实纵场下非均匀剂量的指数矩及真实配偶时间指数矩。依赖[纯二荷交换](../../non-gaussianity/radiallaw/charge.md)与 P11 首节。实轴上的奇数标签表用一枚虚设腿补奇偶，已读纵横色分量的平方振幅分别按 Dirichlet 条件分割。这允许倾斜逐对撤去，且各对剂量可不同。由此接[双体窗远距平方和](../surplus/distance.md)和[内区响应](../surplus/window.md)。
* P13 [补场后的两次计时](row.md)用 P5、P6 与 P11。在内区有纵场下界 $h_0$ 和磁化下界 $c_0a_s$ 时，场端间真实单路的两次计时平均行和至多 $C c_0^{-C'} b_s^2/(h_0a_s)$。给全格补齐次场时，末段另用 P14 的纯齐次场估计 (2)，该估计仅依赖 P10 和齐次状态方程。
* P14 [均匀补场](budget.md)由 P10、P12、[横向二次式](../surplus/quadratic.md)、[近远分组](../surplus/window.md)与[局部斜率](../surplus/local.md)得全格二荷均方响应，允许总量 $O(J^{3-\delta})$，$\delta>0$ 任意。补入纯齐次场的三次幂点态上界只用于两条均直配的项。
* P15 [低于体积的总量](volume.md)取代 P14 的 $J^\epsilon$ 损失。依赖 P12 的非均匀倾斜与逐对撤去、P13、P14 以及[体窗远距比较](../surplus/distance.md)。对支撑可用 $O(J^3)$ 个边长 $s$ 的盒覆盖的 $0\le d\le h$，二荷均方根变化在 $b_s$ 单位至多为 $C(\sum d_xm_x(h)/J^3)^\eta$，$\eta>0$ 固定。没有该支撑条件时可在总量中以 $m_x(h)+a_s$ 代替 $m_x(h)$。仍须处理直接计入总量会很大的硬端。

## 分组硬端

* P16 [两组纵场的共同配偶数](route.md)用[两次定向的分色](../../large-charge/derivative.md)、[二分匹配表示](../../sector/matching.md)与删路鞅，将任意两组端点的重复配偶数方差上盖为两组间的横向贯穿量。接[局部方差检验](../surplus/local.md)，得两组纵向二荷导数乘积的界 (9)。纯有限图，待复核。
