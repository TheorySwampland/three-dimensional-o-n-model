# 两种接合的协方差与齐次磁化

三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态，研究推导待复核。W 指[非零全格距磁极限](../normalization.md)。采用一荷和二荷的点单位 $a_s,b_s$，$h_s=1/(s^3 a_s)$。齐次正场下两项磁化为 $m=M(h)$ 和 $U=U(h)$。令 $s=s(m)$ 满足 $m\asymp a_s$ 且 $m\le\epsilon_0 a_s$，$q=hms^3$。

| 编号 | 结论 | 依赖与适用范围 |
|---|---|---|
| S1 | [两种接合的差](response.md)在 $q\to0$ 时使 $h\partial_h\log U\to0$ | W 及[横向二荷平方和条件](response.md)。用[纯荷匹配](../pulse/matching.md)、[同终点消失](../conductance/alternate.md)、[交点总时间下尾](../antibubble/tail.md)、[跨层接合](../conductance/crossing.md)和[开迹条数投影](../conductance/variance.md) |
| S2 | [略降场强](selection.md)后 S1 排除 $q\to0$，得 $M(h_s)\asymp a_s$、$U(h_s)\asymp b_s$ | W、S1、[横向二荷行和上界](../pulse/bound.md)、[二荷定标](../arm/calibrate.md)、[小场幂](../../large-charge/pinnedcharge.md#两个直接推论与限制) |
| S3 | [任意一组场端的内区响应](local.md)按重复配偶与两种接合的方差计费。齐次情形可另证 S1，省去分支下尾和同终点消失 | 有限图。[交点二次式](../conductance/square.md)、[混合矩](../conductance/crossing.md)、[右半平面](../../lee/slit.md)，S1 的同号三条开迹恒等式和二次系数 |
| S4 | [负纵向平方下的横场二次变分](quadratic.md)允许把二荷加到普通横腿上。中介端费用另付一次接合，旋转有显式接触项 | 有限图。[协方差比较](../../continuity/real-wick.md)、[普通两腿](../arm/pairing.md)、[振幅格条件](../amplitude/ward.md) |
| S5 | [两座体窗的远距二荷平方和](distance.md)比单盒单位多距离比的 $4\Delta-\eta$ 次幂。允许非平移不变的纵场 | W、S4、[二荷改权](../pulse/tilt.md)和[一枚远端](../../large-charge/onefar.md)。需所列局部矩及普通近邻窗下界 |
| S6 | [只算所动场端的剂量](window.md)时，半径比平方的预算仍使内区二荷响应均方趋零 | S2、S3、S5、[内区局部矩](../pulse/local.md)。完整 $Q_{10R}$ 内的场至多 $C/(s^3 a_s)$、$W_R\lesssim a_s$ |

这些推导没有使用标准柱曲率或固定剂量正场检验。S2 不直接涉及横向二阶矩长度，也没有把有限场上界传到全正边界。S5、S6 中的磁化指数用 $2\Delta$ 表示，避免与本页的正场参数 $q$ 混用。
