# 稀疏真角与穿壳

三维最近邻零场自由 XY 取 $\beta_\chi$，不识别有序阈值。下列为研究推导，待复核。W 指[非零全格距磁极限](../normalization.md)，H 指[标准柱曲率界](../../os/vector/twist.md)。

| 编号 | 结论 | 依赖及范围 |
|---|---|---|
| F1 | [任意位置表的单点预测](reveal.md)给未读点的高谐波平方与一次谐波四次平均界。权和只付 $\sum p_i^2$ 和该点到真端的距离项 | [有界预测与换根](../witten/lattice.md)、[高斯到独立披露](../concentration/reveal.md)。仅需全正单臂 $W_l\lesssim l^{-b}$，$b>1/2$，W、H 足够 |
| F2 | [真角与磁报告的替换](compare.md)保留两端条件互信息、平均分隔散度、条件总变差及掩膜波动。体积抽点数可达任意 $R^d$，$d<3/2$ | F1 和[逐点替换](../risk/dilute.md)。在 W、H 下由[严格真二荷指数](../endpoint/coincidence.md)可取 $d>D_2$ |
| F3 | [局部同号两腿合并](diagonal.md)在任意弱外图上将一个双窗上界压到同一区域的真二荷一访 | W、[好行](../amplitude/point.md)、[背景开迹二访](../../switch/background.md)。加 H 和[次幂硬端替换](../smoothing/exchange.md)，给出普通桥的命中到时间比较 |
| F4 | [远处删圈的小盒保护](protect.md)允许先给一条完整普通桥再在盒外删圈。任意强度下仍可按固定比例保留内部未动的那些图 | H、[条件真空](../winding/soup.md)、[两色穿越](../risk/jointarms.md)。不需 W |
| F5 | [无标记的中段穿壳](transit.md)在首次到达以前给 $R^{3-D_2-\epsilon}$ 的实际时间与不同点数下尾，例外质量为伸缩指数小 | W、H，F3、F4 及[上占据](../amplitude/occupation.md)。允许壳外任意删弱 |
| F6 | [逐点精度 $R^{-3+D_2+\epsilon}$ 的真实屏蔽](screen.md)给完整真端的条件互信息伸缩指数上界。还可只在随机入选小片按片宽上剂量 | W、H，F5、[真实标记路](../../continuity/noisy-path.md)与[分隔表](../smoothing/screen.md)。仅用 W 时，正路上界本身在 $R^{D_2-\epsilon}$ 份真角处仍可保留原量级，精确阈值见文中 (4) |
| F7 | [次幂下尾与无放回取片](mesh.md)。阈值 $\Gamma_R e^{-z}$ 处的下尾至多 $C e^{-c z^2}$，$z\gtrsim\sqrt{\log R}$。若 $\log N\gg\sqrt{\log R}$，两尺度间无放回取片只需 $N^{D_2+\epsilon}$ 片 | W、H，F5、F6 与[变阶上占据](../amplitude/relative.md) |
| F8 | [多档立方体上的稀疏真角](tree.md)。对 $D_2<d<3/2$，可选 $\asymp R^d$ 枚彼此相距正幂的确定真角，在任何半径 $t$ 盒内至多 $Ct^d$ 枚。真角和同一多档支撑上的高斯表均使完整真端条件互信息小于任意负幂，取得的终端信息相差至多负幂 | W、H，F7、F2。档数趋无穷，相邻档距亦趋无穷 |
| F9 | [有真壁时的弱磁窗](buffer.md)给一批线性截断报告的联合似然及加读一窗的高概率界，不要求对角和小 | W、H，[任意外角比较](../../ising-ii/annulus/twist.md)及[指定配偶](../arm/vacuum.md) |
| F10 | [保留小概率通道](relay.md)将一枚有界密度报告对外部的信息换成磁窗和一张有界的壁报告。已有低剂量窗可一起进入缓冲区 | F9、[首荷主积](../replica/block.md)。步长指数可逼近 $2(D_2-\Delta)$ |
| F11 | [逐档稀释](thin.md)控制全部既有低磁窗和近邻位置，使 $\asymp R^d$ 枚真角的外部信息由纯磁窗支配至负幂误差 | F10 及 $D_2<3/2$，$d$ 略大于 $D_2$。不需预设任意有界内读数的磁恢复 |
| F12 | [多道分隔带的磁窗屏蔽](band.md)用全部旧带作前缀，给只读 $\le C R^d$ 枚中间尺度两色磁窗时完整真端条件互信息的负幂界 | F5、F6、F11 及[分离步骤高阶估计](../amplitude/relative.md)。所有磁窗边长至少为格距的倒数的一个正幂 |
| F13 | [稀释整张真壁](block.md)从宽 $r$ 的真格盒出发，在以前的低磁窗中保留整个外壁。只需 $N=R/r\ge\exp(A\sqrt{\log R})$，坏集只付端与整个厚壳的密度矩 | F9、F11、[整真盒的平方根比较](../replica/entropy.md)、[单步平方响应比较](../transmission/compare.md) |
| F14 | [格距次幂精度的整壳屏蔽](near.md)。选择一条正比例厚壳，逐点高斯的磁化率单位精度至多 $\exp(C\sqrt{\log R})$ 时，完整真端条件互信息至多 $\exp(-c\sqrt{\log R})$。另有 $N^d$ 份线性磁窗版 | W、H，F7、F12、F13。高斯表的每一点用同一精度，壳外径允许在列出的区间内选择 |

未将 F14 的剂量降到格距无关的磁化率单位。W、H 及单盒恢复仍待证明。
