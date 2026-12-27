# 从原格消元到不动场弧的解析坐标

**研究推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 零场自由态。记 $P$ 为伸缩不动磁聚点，$E_P$ 为内部及立方不变的能量三磁层。除 A6 外在基点用 $\mathcal K_P=\mathcal H_P$，不假定其它不动场满足同样的等式。以下结论都不预设真实割线。

[Ising II 的解析图](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/PolymerChart.lean#L85)将实际读数的识别和独立复变量上的有界延拓分开。XY 的[平均后验估计](../rayleigh/obstruction.md)在稀有事件上有解析性障碍。本目录选用任意多条原格消元链的磁矩，限定一次插入所动的链数，换取可迭代的全纯界。实际识别只用磁谱及原格散度的分离配对。

## 依赖图

| 编号 | 结果 | 直接依赖 |
| --- | --- | --- |
| A1 | [带标记的磁矩表](network.md)对每枚标记保留 $B^{-20}$，只按磁腿及链数付常数 | [自由壁收缩](../copy/filter.md)、[多盒删边](../transmission/finite.md#一份真场上的多盒)、[全尺度柱曲率](../cofinal/bound.md) |
| A2 | [空隙和切口](geometry.md)控制插入位置的积分，给所有改图的共同权 | A1 的几何定义 |
| A3 | [两端围道](resolvent.md)给三次投影、单腿接触和无穷远积分的全纯延拓 | A1–A2、[低带更新](../copy/renew.md)、[完整带](../copy/physical.md)、[首层](../screening/low.md) |
| A4 | [一次插入](insertion.md)给任意秩的全纯场 $V_u:X_\eta\to X_{\eta'}$，界为 $C|u|/(\eta'-\eta)$ | A1–A3、[三次响应](../isolation/insertion.md)、[本层减项](../isolation/resonance.md) |
| A5 | [有限控制路径](flow.md)对整张表给收敛的齐次展开和唯一性，另有闭路的二阶必要条件 | A4、[忠实性](../modulus/detect.md) |
| A6 | [真实访问的平均引理](average.md)在有限相对长度下把端点差识别为精确三次方向，允许四次附近根分裂 | [实际格长速度](../copy/speed.md)、[自由壁传递第一式](../copy/relay.md)、[散度峰的旋度代数](../copy/peak.md) |
| A7 | [实际不动场弧](visit.md)在秩一时解析到两端，任意秩在有界变差时由有限组有向磁路径唯一决定。给基点任意阶检验 | A3–A6、[秩一总变差](../comparison/variation.md)、[同层谱斜率](../copy/renew.md) |

## 适用范围

* 若同一次访问的极限整段不动，秩一的结论只需上述基点条件。任意阶检验使用收敛的解析解，允许所有低阶系数都退化。
* 任意秩时，若访问的 $H_\nu$ 总量有界且极限整段不动，则全部磁矩由起点和 $r=\dim E_P$ 个点磁矩的有向路径恢复。改变路径可能改变终值。这里没有假定存在开集上的不动场参数族。
* 尚未将该构造延及任意非静止实际轨道的有限中心漂移，也没有由此得到 [Ising 型真实相对配对](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Model/Report/Spatial/ActualRelative.lean#L28)。全格距唯一性仍待证明。
