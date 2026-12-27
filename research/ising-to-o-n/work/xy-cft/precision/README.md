# 在任意磁秩保留局部概率的相对精度

**研究推导，待复核。** 沿无非磁三次正底基点附近的长访问。$p_j$ 为实际字母律，$q$ 为固定的磁不动报告律，$d\downarrow0$ 是所需窗口内加权混合距离的上盖。以下不要求在三次方向配准任何柱读数。

| 编号 | 结果 | 直接依赖 |
|---|---|---|
| P1 | [保留全部磁三次方向的整盒检验](input.md) | [平移差及小势](../trial/flux.md)、[整盒检验](../trial/pair.md)、[多壳](../equator/detector.md) |
| P2 | [双侧镜像比较](double.md)，局部费用的主项始终乘整对的概率，余项保留两枚小壁 | P1、[双端展开](../equator/remainder.md)、[镜像几何](../extended/reflection.md) |
| P3 | [任意字母事件在四倍自由盒下的上盖](scale.md)，相对于固定参照概率只付常数及任意大的幂 | P2、[单镜到整壁](../screen/crossbox.md)、[固定场高矩](../multiplication/weak.md) |
| P4 | **[增长盒上的相对精度](ratio.md)**。对每个预定的 $M$，例外总质量 $d^M$ 外的对数比为 $O(d^\sigma)$ | P1、P3。所需的对数时间倍数可依赖 $M$，空间及相对误差的幂可固定 |
| P5 | [相对精度把整盒一次式升回原来的 $\rho$ 阶范数](tangent.md)，一组有限柱检出距离 | P4、[整盒响应](../equator/reverse.md)、[峰盒半宽](../rarity/peak.md)。局部距离有共同上盖 |
| P6 | [离两端的深度大于任意倍的速度对数](depth.md) | [真实表方程](../analytic/drift.md)、[全轴不动](../equator/global.md)。任意秩 |
| P7 | **[任意秩的实际一步由同一组三次柱检测](speed.md)**，当前距离上盖适用于任意预定对数窗口 | P5–6、[不同重启深度](../analytic/chain.md)、[固定核的切向](../analytic/limit.md)。沿速度包络不低于指定时间尾的时刻 |
