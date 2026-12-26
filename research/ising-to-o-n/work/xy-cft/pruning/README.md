# 真实纵场下的预删与换端

三维最近邻自由 XY 在 $\beta_\chi$ 的原格推导，均待复核。W 是[全格距磁极限](../normalization.md)，H 是[标准柱曲率界](../../os/vector/twist.md)。$M_1$ 与[单根硬端](../screening/single.md)同域，$\Lambda_L$ 为[普通桥命中常数](../wire/hard.md)。

* P1 [同场预删 (1)–(2)](field.md#在真实场中预删)把纵场腿间的路与真空圈一同按时间删除。有限图换序保留删除事件，H 给局部保护。依赖[先读场路](../pole/unmarked.md)、[条件圈](../winding/soup.md)、[场路保护](../wire/field.md)及[远圈保护](../fractal/protect.md)。
* P2 [局部命中改为单个一荷硬端 (3)](field.md#一荷硬端的费用)控制 $x$ 到实际场的路，右侧仍取同场横向核，允许远处另加任意非负时间剂量。依赖 P1、[两端角转动](../../lee/phase/angle.md)、[全对齐比较](../../ising-ii/annulus/twist.md)。不带时间剂量时只用场路保护与角比较。
* P3 [两臂换端 (1)](transfer.md)给 $\Lambda_{\le R}\lesssim_{\epsilon,\theta}M_{\le\theta R}^{2+\epsilon}$，依赖 P2、[两路共同访问](../kelvin/field-cut.md)、[保留真实配偶](../tilt/mixed.md)、[双窗及一访](../wire/pair.md)与[已有的对数幂上界](../fractal/series.md)。与[横色 FK 路线](../screening/single.md)给出的一致有界等价互补。
* P4 [一端完整的普通桥 (1)–(2)](window.md)只要求在与端窗隔开的厚带上，以真实总质量为单位，极限时间无零原子。这与固定剂量正场检验 U 等价。依赖 P2、P3、[带场一访](../wire/field.md)、[窗内单点](../arm/point.md)、[远处预删](../fractal/protect.md)、[固定剂量等价](../screening/layer.md)和[反向相对下尾](../screening/time.md)。

P2 至 P4 取 W、H。尚未从二者推出 P4 的无零原子。已有[单端正锥下尾](../arm/weakcone.md)在端窗与时间带间留隙时仍有固定误差。

* P5 [稀疏余图的正曲率 (1)–(2)](residual.md)。W、H 下，若 U 失效，则可用至多 $N^\sigma$ 条同号普通腿接入纵场，使一座固定比例的硬盒对该场仍有正曲率，周围体窗磁化却低于 $C a_s N^{-A}$。$\sigma>0$ 可任意小，$A$ 可任意大，几何比例随后固定。余图污染的 $s/N$ 盒数有严格低于二的幂界。反向在 U 下排除所有同类确定余图。依赖[同场插入](../marked/aperture.md)、[硬接线阶乘界](../smoothing/ladder.md)、[一枚活动腿](../report/gate.md)、[单路覆盖数](../aperture/factorial.md)及[逐窗加场](../screening/layer.md)。
