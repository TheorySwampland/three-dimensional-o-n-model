# 强场整圈的条件信息

在三维最近邻自由 XY 的磁化率端点工作，固定一份伸缩不动的磁聚点 $P$，使用完整物理网。下列均为研究推导，待复核。$m=T^{1/(3-\Delta)}$ 是场强给出的逆长度，$m(P)$ 是该不动场的角势。

| 编号 | 结果 | 依赖与范围 |
|---|---|---|
| E1 | [强源真弧上的半径平均](../selection/hinge.md)。一段真弧外侧厚 $w$ 的短帽对尺度 $l$ 的整份框外的量子条件信息，沿球面半径积分至多 $C_\epsilon m^\epsilon(w/l^2)\log(e l^2/w)$ | [强源开缝](../selection/opening.md)、[共弦](../secant/crescent.md)、[直边薄帽](../selection/patch.md)、[盘外制备](../selection/prepare.md)。$w\le c l^2$，不限制 $l$ 的下界 |
| E2 | [正角表的绝对值和小角质量](coarse.md)。$m(P)+\mathcal F(P)\le0$，相反数的两倍正是 $h\lesssim m^{-\sigma}$ 的强源条件信息尾和极限，任意 $0<\sigma<1/3$ | E1、[缩隙](../hitting/narrow.md)、[真源纬圈](../secant/latitude.md)、[赤道接触项](../secant/crease.md)。尚需排除小角集中 |
| E3 | [两个支点的真弧薄口](pivot.md)。E1 的 $w/l^2$ 可以换成 $w/l$，对大圆另有不经半径平均的 $C_\epsilon m^\epsilon(w/l)\log(e/w)$ | E1、[两支点](../entropy/band.md)、[开缝](../selection/opening.md)。在任意小框内保留完整远端 |
| E4 | [分段换弧与加长](shoulder.md)。大圆上的薄口可以按长度加长，在整份半框条件下保持相对厚度乘对数 | E3、[横截框](../selection/fold.md)。容许局部几次小斜率换弧，非大圆需相应半径平均 |
| E5 | [实源两次推进](boost.md)。以整半球为参考，间隔 $R$ 的两处厚 $h$ 变化，条件信息至多 $C_\epsilon m^\epsilon(1+d/R)(h/R)^2\log(eR/h^2)$ | E4、[有源 de Sitter 作用](../fixed/desitter.md)、[两次反向推进](../pairsector/boost.md)。$d$ 是一侧长度，允许内外同时变化 |
| E6 | [球面格胞的真弧误差](cell.md)。整网 Haar 平均后，任一真弧的一格宽带相对固定整框外的量子条件信息趋零 | E3 的旋转几何、[在横截处变宽](../membrane/pinch.md)、[真实制备](../selection/prepare.md)。在固定强度下，允许框缩至格距的十分之一次方 |
| E7 | [带余量的给定替换和逐胞积分](mark.md)。把两份给定间的正增量在球面上沿运动轨道积分，两端正离时可按 E6 在横截带换回真实给定 | E6、[链式](../fixed/matrix.md)、[精确对偶](../cofinal/exact.md)。上界需保留两端的伸缩余量 |
| E8 | [逐胞估计的尖端分档](fine.md)。沿单调弧穿越，在添加片同另一端共有二次接点时可以先在 $e$ 截短，归一前余量上极限 $C_\epsilon m^\epsilon e\log(C/e)$ | E3–4、E6–7。固定运动后送格胞宽度趋零，只在离端点正距的活动弧上读取逐胞密度 |
| E9 | [球面双弧的整外部](biarc.md)。固定端点与切线，转动内接点，得到接点邻域逐胞密度积分至多 $C_\epsilon m^\epsilon R^{-1}\log(e/R)$，强场时另有 $C_\epsilon m^{-1/4+\epsilon}R^{-2}$ | E3、E4、E7、E8、[开缝](../selection/opening.md)。两半径需联合平均，曲率互离 |
| E10 | [内带的相切](interior.md)。同右弧不同左弧，以整半球补足外面，在右侧第 $q$ 档读出的积分乘 $q^2$ 至多 $C_\epsilon m^\epsilon R^{11/10}\log(e/R)$，强场时另有 $C_\epsilon m^{-1/4+\epsilon}$ | E3、E5、E7、E8、[开缝](../selection/opening.md)。截短后中间换底，保留真实外部半球 |
| E11 | [端弧加权读数](pressure.md)。双弧夹住两份给定后用 $R=q^{24/25}$，按速度加权可对第 $q$ 档求和，总上盖 $O(m^{-1/1000})$ | E7、E9、E10。先限于固定有限档，再由共同上盖求和 |
| E12 | [强源整圈](loop.md)。在每个伸缩不动磁聚点有 $m(P)+\mathcal F(P)=0$ | E2、E9、E11、[真源纬圈](../secant/latitude.md)、[接触项](../secant/crease.md)。最短弧改用纬度与半径的独立平均，先格胞、再开角、最后强场 |
| E13 | [按绝对长度读取真实访问](length.md)。沿每个有界长度的实际极限曲线，不动时刻的磁矩导数几乎处处来自共同有界的三次插入。依次访问的连续不动场曲线只能在同一势水平 | E12、[球面常数的共同逼近](../hitting/infinitesimal.md)、[访问平均](../analytic/average.md)。不需排除非磁荷。连续选点的每个正长水平段迫使实际绝对长度发散 |
