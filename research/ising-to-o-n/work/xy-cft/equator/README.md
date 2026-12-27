# 强场整圈的条件信息

在三维最近邻自由 XY 的磁化率端点工作，固定一份伸缩不动的磁聚点 $P$，使用完整物理网。下列均为研究推导，待复核。$m=T^{1/(3-\Delta)}$ 是场强给出的逆长度，$m(P)$ 是该不动场的角势。

| 编号 | 结果 | 依赖与范围 |
|---|---|---|
| E1 | [强源真弧上的半径平均](../selection/hinge.md)。一段真弧外侧厚 $w$ 的短帽对尺度 $l$ 的整份框外的量子条件信息，沿球面半径积分至多 $C_\epsilon m^\epsilon(w/l^2)\log(e l^2/w)$ | [强源开缝](../selection/opening.md)、[共弦](../secant/crescent.md)、[直边薄帽](../selection/patch.md)、[盘外制备](../selection/prepare.md)。$w\le c l^2$，不限制 $l$ 的下界 |
| E2 | [正角表的绝对值和小角质量](coarse.md)。$m(P)+\mathcal F(P)\le0$，相反数的两倍正是 $h\lesssim m^{-\sigma}$ 的强源条件信息尾和极限，任意 $0<\sigma<1/3$ | E1、[缩隙](../hitting/narrow.md)、[真源纬圈](../secant/latitude.md)、[赤道接触项](../secant/crease.md)。尚需排除小角集中 |
| E3 | [两个支点的真弧薄口](pivot.md)。E1 的 $w/l^2$ 可以换成 $w/l$，对大圆另有不经半径平均的 $C_\epsilon m^\epsilon(w/l)\log(e/w)$ | E1、[两支点](../entropy/band.md)、[开缝](../selection/opening.md)。在任意小框内保留完整远端 |
