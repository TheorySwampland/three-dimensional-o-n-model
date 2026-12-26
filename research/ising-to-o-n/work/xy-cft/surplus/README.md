# 两种接合的协方差与齐次磁化

三维最近邻铁磁 XY 在 $\beta_\chi$ 的零场自由态，研究推导待复核。W 指[非零全格距磁极限](../normalization.md)。采用一荷和二荷的点单位 $a_s,b_s$，$h_s=1/(s^3 a_s)$。齐次正场下两项磁化为 $m=M(h)$ 和 $U=U(h)$。令 $s=s(m)$ 满足 $m\asymp a_s$ 且 $m\le\epsilon_0 a_s$，$q=hms^3$。

| 编号 | 结论 | 依赖与适用范围 |
|---|---|---|
| S1 | [两种接合的差](response.md)在 $q\to0$ 时使 $h\partial_h\log U\to0$ | W 及[横向二荷平方和条件](response.md)。用[纯荷匹配](../pulse/matching.md)、[同终点消失](../conductance/alternate.md)、[交点总时间下尾](../antibubble/tail.md)、[跨层接合](../conductance/crossing.md)和[开迹条数投影](../conductance/variance.md) |
| S2 | [略降场强](selection.md)后 S1 排除 $q\to0$，得 $M(h_s)\asymp a_s$、$U(h_s)\asymp b_s$ | W、S1、[横向二荷行和上界](../pulse/bound.md)、[二荷定标](../arm/calibrate.md)、[小场幂](../../large-charge/pinnedcharge.md#两个直接推论与限制) |

这两步没有使用标准柱曲率或固定剂量正场检验。S2 不直接涉及横向二阶矩长度，也没有把有限场上界传到全正边界。
